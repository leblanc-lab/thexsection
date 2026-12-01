"""Fetch the day's arXiv announcements for the configured categories.

Default mode reads the per-category Atom feeds (exactly the day's announced
papers). On big listings (Tuesdays, the first day after a holiday) arXiv can
publish the RSS feed hours after the listing itself (2026-12-01: listing at
~01:00 UTC, feed at 09:22 UTC), so an empty feed is checked against
arxiv.org/list/<cat>/new. If that page is dated today, the IDs come from it
and the metadata from the export API; if it is dated earlier, there was no
announcement today (weekend/holiday). `--backfill YYYY-MM-DD` instead queries the export API by submission
date — an approximation of that day's announcement list, for testing and for
recovering missed days.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time

import feedparser
import httpx

from .common import ARXIV_ID, data_path, load_config, parse_date

FEED_URL = "https://rss.arxiv.org/atom/{cat}"
EXPORT_URL = (
    "http://export.arxiv.org/api/query?search_query={query}"
    "&start={start}&max_results=200&sortBy=submittedDate&sortOrder=descending"
)

ID_RE = re.compile(f"({ARXIV_ID})")

LIST_URL = "https://arxiv.org/list/{cat}/new?skip=0&show=2000"
API_URL = "https://export.arxiv.org/api/query"
API_CHUNK = 100
PAUSE = 3.0  # arXiv asks for >=3 s between automated requests
RETRIES = 4
LISTING_DATE_RE = re.compile(r"Showing new listings for \w+, (\d{1,2} \w+ \d{4})")
LISTING_SECTIONS = {
    "new submissions": "new",
    "cross submissions": "cross",
    "replacement submissions": "replace",
}
LISTING_ID_RE = re.compile(rf'href\s*=\s*"/abs/({ARXIV_ID})"\s+title="Abstract"')


def _clean_abstract(summary: str) -> str:
    # Feed summaries look like "arXiv:2507.01234v1 Announce Type: new\nAbstract: ..."
    text = re.sub(r"^arXiv:\S+\s+Announce Type:\s*\S+\s*", "", summary).strip()
    text = re.sub(r"^Abstract:\s*", "", text)
    return re.sub(r"\s+", " ", text).strip()


def _entry_to_paper(entry) -> dict | None:
    m = ID_RE.search(entry.get("id", "")) or ID_RE.search(entry.get("link", ""))
    if not m:
        return None
    authors = [a.get("name", "") for a in entry.get("authors", [])]
    # The rss.arxiv.org feeds put the whole author list in one dc:creator string.
    if len(authors) == 1 and "," in authors[0]:
        authors = [a.strip() for a in authors[0].split(",")]
    tags = [t["term"] for t in entry.get("tags", [])]
    return {
        "id": m.group(1),
        "title": re.sub(r"\s+", " ", entry.get("title", "")).strip(),
        "authors": authors,
        "abstract": _clean_abstract(entry.get("summary", "")),
        "primary_category": tags[0] if tags else "",
        "categories": tags,
        "announce_type": entry.get("arxiv_announce_type", "new"),
    }


def parse_listing(html: str) -> tuple[dt.date | None, dict[str, str]]:
    """A /list/<cat>/new page: its announcement date and {arXiv id: announce type}."""
    m = LISTING_DATE_RE.search(html)
    day = dt.datetime.strptime(m.group(1), "%d %B %Y").date() if m else None
    ids: dict[str, str] = {}
    for section in html.split("<h3>")[1:]:
        heading = section.split("</h3>", 1)[0].strip().lower()
        kind = next((v for k, v in LISTING_SECTIONS.items() if heading.startswith(k)), None)
        if kind:
            for arxiv_id in LISTING_ID_RE.findall(section):
                ids.setdefault(arxiv_id, kind)
    return day, ids


def fetch_metadata(ids: list[str]) -> list[dict]:
    """Title/authors/abstract/categories for known IDs from the export API."""
    papers = []
    for i in range(0, len(ids), API_CHUNK):
        chunk = ids[i:i + API_CHUNK]
        for attempt in range(RETRIES):
            time.sleep(PAUSE * (attempt + 1))
            try:
                response = httpx.get(API_URL, params={"id_list": ",".join(chunk), "max_results": len(chunk)},
                                     timeout=120, follow_redirects=True)
                response.raise_for_status()
            except httpx.HTTPError as exc:
                print(f"  ! export API: {exc}", file=sys.stderr)
                continue
            feed = feedparser.parse(response.content)
            if feed.entries:
                break
        else:
            raise RuntimeError(f"export API returned nothing for {len(chunk)} listed IDs after {RETRIES} tries")
        for entry in feed.entries:
            paper = _entry_to_paper(entry)
            if paper:
                paper["primary_category"] = entry.get("arxiv_primary_category", {}).get(
                    "term", paper["primary_category"]
                )
                papers.append(paper)
    return papers


def fetch_announcements(cat: str, announce_types: list[str], date: dt.date) -> list[dict]:
    """One category's announcements for `date`, from RSS or, if the feed is still
    empty, from the listing page + export API. [] means no announcement today."""
    response = httpx.get(FEED_URL.format(cat=cat), timeout=60, follow_redirects=True)
    response.raise_for_status()
    feed = feedparser.parse(response.content)
    if feed.bozo or not feed.version:
        raise ValueError(f"Invalid arXiv feed for {cat} (HTTP {response.status_code})")
    print(f"  {cat}: {len(feed.entries)} entries (feed updated {feed.feed.get('updated', '?')})",
          file=sys.stderr)
    papers: dict[str, dict] = {}
    if feed.entries:
        for entry in feed.entries:
            paper = _entry_to_paper(entry)
            if paper and paper["announce_type"] in announce_types:
                papers.setdefault(paper["id"], paper)
        return list(papers.values())

    time.sleep(PAUSE)
    listing = httpx.get(LIST_URL.format(cat=cat), timeout=60, follow_redirects=True)
    listing.raise_for_status()
    day, ids = parse_listing(listing.text)
    if day is None:
        raise ValueError(f"Could not read the listing date from {LIST_URL.format(cat=cat)}")
    if day != date:
        print(f"  {cat}: no announcement for {date} (latest listing: {day})", file=sys.stderr)
        return []
    wanted = [i for i, kind in ids.items() if kind in announce_types]
    if not wanted:
        print(f"  {cat}: the {day} listing has no {'/'.join(announce_types)} entries", file=sys.stderr)
        return []
    print(f"  {cat}: feed not published yet, but the {day} listing is up with {len(wanted)} "
          f"{'/'.join(announce_types)} entries; fetching them from the export API", file=sys.stderr)
    for paper in fetch_metadata(wanted):
        if paper["id"] in ids:
            paper["announce_type"] = ids[paper["id"]]
            papers.setdefault(paper["id"], paper)
    if len(papers) < len(wanted):
        print(f"  ! {cat}: export API returned {len(papers)} of {len(wanted)} listed papers", file=sys.stderr)
    return list(papers.values())


def fetch_feeds(categories: list[str], announce_types: list[str], date: dt.date) -> list[dict]:
    papers: dict[str, dict] = {}
    for i, cat in enumerate(categories):
        if i:
            time.sleep(PAUSE)
        for paper in fetch_announcements(cat, announce_types, date):
            papers.setdefault(paper["id"], paper)
    return list(papers.values())


def fetch_backfill(categories: list[str], date: dt.date) -> list[dict]:
    """Approximate a past day's list via the export API (by submission date)."""
    cat_query = "+OR+".join(f"cat:{c}" for c in categories)
    day = date.strftime("%Y%m%d")
    query = f"%28{cat_query}%29+AND+submittedDate:[{day}0000+TO+{day}2359]"
    papers: dict[str, dict] = {}
    start = 0
    while True:
        feed = feedparser.parse(EXPORT_URL.format(query=query, start=start))
        if not feed.entries:
            break
        for entry in feed.entries:
            paper = _entry_to_paper(entry)
            if paper:
                paper["primary_category"] = entry.get("arxiv_primary_category", {}).get(
                    "term", paper["primary_category"]
                )
                papers[paper["id"]] = paper
        if len(feed.entries) < 200:
            break
        start += 200
        time.sleep(3)  # export API asks for >=3s between requests
    return list(papers.values())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--date", help="label for the output file (default: today)")
    ap.add_argument(
        "--backfill",
        metavar="YYYY-MM-DD",
        help="fetch by submission date from the export API instead of today's feeds",
    )
    args = ap.parse_args()

    cfg = load_config()["arxiv"]
    if args.backfill:
        date = parse_date(args.backfill)
        papers = fetch_backfill(cfg["categories"], date)
    else:
        date = parse_date(args.date)
        papers = fetch_feeds(cfg["categories"], cfg["announce_types"], date)

    if not papers:
        print(f"No papers for {date}: no announcement today (weekend/holiday) — nothing to do.")
        return 0

    path = data_path(date)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for paper in sorted(papers.values() if isinstance(papers, dict) else papers, key=lambda p: p["id"]):
            f.write(json.dumps(paper) + "\n")

    by_cat: dict[str, int] = {}
    for p in papers:
        by_cat[p["primary_category"]] = by_cat.get(p["primary_category"], 0) + 1
    summary = ", ".join(f"{c}: {n}" for c, n in sorted(by_cat.items()))
    print(f"Wrote {len(papers)} papers to {path} ({summary})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
