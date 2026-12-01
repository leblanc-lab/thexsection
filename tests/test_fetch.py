import datetime as dt
import unittest
from unittest.mock import Mock, patch

from pipeline import fetch

LISTING = """
<h3>Showing new listings for Tuesday, 1 December 2026</h3>
<dl id='articles'>
<h3>New submissions (showing 1 of 1 entries)</h3>
<dt><a href ="/abs/2611.37986" title="Abstract" id="2611.37986">arXiv:2611.37986</a></dt>
</dl>
<dl id='articles'>
<h3>Cross submissions (showing 1 of 1 entries)</h3>
<dt><a href ="/abs/2611.40001" title="Abstract" id="2611.40001">arXiv:2611.40001</a></dt>
</dl>
<dl id='articles'>
<h3>Replacement submissions (showing 1 of 1 entries)</h3>
<dt><a href ="/abs/2610.11111" title="Abstract" id="2610.11111">arXiv:2610.11111</a></dt>
</dl>
"""

TODAY = dt.date(2026, 12, 1)


def api_entry(arxiv_id, primary):
    return dict(id=f"http://arxiv.org/abs/{arxiv_id}v1", title="T", summary="S",
                authors=[{"name": "A. One"}, {"name": "B. Two"}],
                tags=[{"term": primary}], arxiv_primary_category={"term": primary})


def get(feed_text="", listing=LISTING):
    """httpx.get stub: RSS feed, listing page or export API depending on the URL."""
    def _get(url, **kwargs):
        if "rss.arxiv.org" in url:
            return Mock(status_code=200, content=feed_text.encode(), raise_for_status=Mock())
        if "/list/" in url:
            return Mock(status_code=200, text=listing, raise_for_status=Mock())
        return Mock(status_code=200, content=b"api", raise_for_status=Mock())
    return _get


EMPTY_FEED = Mock(bozo=False, version="atom10", entries=[], feed={"updated": "x"})


class ListingTest(unittest.TestCase):
    def test_parse_listing_date_and_sections(self):
        day, ids = fetch.parse_listing(LISTING)
        self.assertEqual(day, TODAY)
        self.assertEqual(ids, {"2611.37986": "new", "2611.40001": "cross", "2610.11111": "replace"})

    def test_empty_feed_with_todays_listing_falls_back_to_export_api(self):
        api = Mock(entries=[api_entry("2611.37986", "hep-ex"), api_entry("2611.40001", "hep-ph")])
        with patch.object(fetch.httpx, "get", side_effect=get()), \
             patch.object(fetch.feedparser, "parse", side_effect=[EMPTY_FEED, api]), \
             patch.object(fetch.time, "sleep"):
            papers = fetch.fetch_announcements("hep-ex", ["new", "cross"], TODAY)
        self.assertEqual({p["id"]: (p["announce_type"], p["primary_category"]) for p in papers},
                         {"2611.37986": ("new", "hep-ex"), "2611.40001": ("cross", "hep-ph")})
        self.assertEqual(papers[0]["authors"], ["A. One", "B. Two"])

    def test_empty_feed_with_older_listing_is_a_no_announcement_day(self):
        with patch.object(fetch.httpx, "get", side_effect=get()), \
             patch.object(fetch.feedparser, "parse", return_value=EMPTY_FEED), \
             patch.object(fetch.time, "sleep"):
            self.assertEqual(fetch.fetch_announcements("hep-ex", ["new"], TODAY + dt.timedelta(days=1)), [])

    def test_export_api_that_never_answers_fails_loudly(self):
        with patch.object(fetch.httpx, "get", side_effect=get()), \
             patch.object(fetch.feedparser, "parse", side_effect=[EMPTY_FEED] + [Mock(entries=[])] * fetch.RETRIES), \
             patch.object(fetch.time, "sleep"):
            with self.assertRaises(RuntimeError):
                fetch.fetch_announcements("hep-ex", ["new"], TODAY)

    def test_unreadable_listing_fails_loudly(self):
        with patch.object(fetch.httpx, "get", side_effect=get(listing="<html>maintenance</html>")), \
             patch.object(fetch.feedparser, "parse", return_value=EMPTY_FEED), \
             patch.object(fetch.time, "sleep"):
            with self.assertRaises(ValueError):
                fetch.fetch_announcements("hep-ex", ["new"], TODAY)


if __name__ == "__main__":
    unittest.main()
