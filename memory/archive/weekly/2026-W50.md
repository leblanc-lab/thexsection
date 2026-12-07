# The Cross Section: rolling synthesis, week ending 2026-12-07

The week ran from 12-01 to 12-07. Its strongest threads were procedural:

- **Agent tooling** settled on a verifier-gated design.
- **Degeneracy audits** spread to new sectors.
- **"Look-elsewhere"** got concrete denominators.

Two results changed conversations:

- **BaBar's internal R(D\*) disagreement** weakened the LFU anomaly.
- **The ²³Na axion window** was replicated by a second, independent detector.

On HVP, the inclusive side looks healthy apart from one experiment (BESIII). BaBar is now inconsistent with itself in two separate places. The ATLAS instanton-like excess and the LZ 248 keV event remain the main open anomalies.

## Running themes

- **Verifier-gated agents (heating up).** Agentic physics tools now pair the LLM with a deterministic check.
  - DiaGen [arXiv:2611.41668](https://arxiv.org/abs/2611.41668) offers byte-identical output as the verifiable step. This follows the design of Petit Rosas and CANON from the prior week.
  - flavorSU [arXiv:2612.00923](https://arxiv.org/abs/2612.00923), ADROIT [arXiv:2611.38197](https://arxiv.org/abs/2611.38197) and FeynFacet (Jäger et al. [arXiv:2612.05480](https://arxiv.org/abs/2612.05480), cross-checked three ways) all follow the same pattern.
  - Usovitsch [arXiv:2612.01580](https://arxiv.org/abs/2612.01580) is the first frontier calculation to document which agent errors validation caught.
  - A parallel weight-editing line runs from Bonnet-Guerrini (11-23) to Maier et al.'s VEFR [arXiv:2611.41264](https://arxiv.org/abs/2611.41264), which accepts an edit only if it improves fits on mock data, and then to Bal et al. [arXiv:2612.00181](https://arxiv.org/abs/2612.00181), who apply it to generator systematics.
- **Identifiability and degeneracy audits (heating up).** This extends November's work into several new areas.
  - At Tera-Z, new physics can be absorbed into fitted SM parameters (Greljo et al. [arXiv:2612.04481](https://arxiv.org/abs/2612.04481)).
  - Spin alignment cannot certify entanglement (Chen et al. [arXiv:2612.04428](https://arxiv.org/abs/2612.04428)), a companion to Aguilar-Saavedra (11-30).
  - The GPD shadow ambiguity is now quantified (Cloët et al. [arXiv:2612.00206](https://arxiv.org/abs/2612.00206)). This is the third such paper, after Čuić and Yu.
  - XLZD likely cannot separate multiple dark-matter species above about 30 GeV (Yaguna [arXiv:2611.40076](https://arxiv.org/abs/2611.40076)).
  - A top-mass calibration holds only within a single tune (Bellagroudi et al. [arXiv:2611.40436](https://arxiv.org/abs/2611.40436)).
- **HVP and HLbL inputs (steady).**
  - Boito et al. [arXiv:2612.02650](https://arxiv.org/abs/2612.02650) find the inclusive $R_{uds}$ data agree with pQCD.
  - Dong et al. [arXiv:2612.03725](https://arxiv.org/abs/2612.03725) publish self-consistent tables of the R ratio and vacuum-polarization factor.
  - Chen et al. [arXiv:2612.04216](https://arxiv.org/abs/2612.04216) give an NNLO π⁰ transition form factor for HLbL.
- **Axions and ultralight fields beyond SN1987A (heating up).**
  - On 12-02, SN1987A still supplied the bounds (Newstead [arXiv:2612.01000](https://arxiv.org/abs/2612.01000); Bell et al. [arXiv:2612.00994](https://arxiv.org/abs/2612.00994)).
  - Later in the week, laboratory and stellar-flux routes took over:
    - The ²³Na searches (see Turning points).
    - Dark-photon sensitivity gained through sidereal-phase strategy alone (Fonoll et al. [arXiv:2611.38175](https://arxiv.org/abs/2611.38175)).
    - OJ 287 bounds on vector clouds that do not depend on how the cloud formed ([arXiv:2612.04512](https://arxiv.org/abs/2612.04512)). These matter after November's depletion mechanisms weakened spin-based bounds.
- **GW phase-transition fragility (steady).**
  - Kersten et al. [arXiv:2612.03636](https://arxiv.org/abs/2612.03636) add matching-scale dependence to the list of scheme choices that move forecasts.
  - Heikinheimo et al. [arXiv:2612.07970](https://arxiv.org/abs/2612.07970) find a rare robust ingredient: the kinetic-energy fraction barely moves.
- **Structure replacing computation (new).**
  - Bresciani et al. [arXiv:2612.06399](https://arxiv.org/abs/2612.06399) obtain three-loop SMEFT anomalous dimensions from unitarity pairing, with no loop integrals.
  - Guedes et al. [arXiv:2612.06402](https://arxiv.org/abs/2612.06402) extend positivity-based sign constraints to dimension six.

## Turning points

- **R(D\*) weakened.** Serao et al. [arXiv:2612.02076](https://arxiv.org/abs/2612.02076) find BaBar's two tags disagree at χ²≈18 for 2 dof. Including the new tag halves the preferred left-handed rate enhancement, from 13.6% to 6.4%, and both dispersion models' intervals include the SM. Future digests should separate "tension with the SM" from "consistency between measurements."
- **²³Na axion window replicated.**
  - NEON [arXiv:2612.04846](https://arxiv.org/abs/2612.04846) and [arXiv:2612.04861](https://arxiv.org/abs/2612.04861) exclude $2.26\times10^{-6}$–$1.26\times10^{-2}$, including the trapping regime where supernova bounds are disputed.
  - SALE [arXiv:2612.07392](https://arxiv.org/abs/2612.07392) reproduces nearly the same window with a passive target read out by a separate detector.
  - The match checks the instruments, not the astrophysics, because both rely on the same predicted stellar flux.
- **Inclusive HVP outlier isolated.** Boito et al. place BESIII more than 3σ above pQCD while the other inclusive data are mutually compatible. The inclusive problem is therefore one experiment, not internal inconsistency.
- **Look-elsewhere denominators.**
  - Niedziela [arXiv:2611.38131](https://arxiv.org/abs/2611.38131) counts 570 unsearched signatures across two, three and four objects.
  - Soffi [arXiv:2611.40953](https://arxiv.org/abs/2611.40953) catalogues reported excesses with links to counterpart searches.
  - Together they give programme-level trials-factor arguments the "elsewhere" that Grosso et al.'s review left undefined.
- **Second calculations agree.**
  - Crosas et al. [arXiv:2612.02397](https://arxiv.org/abs/2612.02397) confirm Cao et al. (11-26) on O(α²) β-decay corrections. The $V_{ud}$ floor stays nuclear.
  - Becher et al. [arXiv:2612.00345](https://arxiv.org/abs/2612.00345) match Buccioni, Fang and Yan on two-loop factorization breaking.

## Open questions

- **BaBar's internal splits.** BaBar now disagrees with itself twice: the R(D\*) tags, and the ISR ππ analyses (~8×10⁻¹⁰), which still hang over exclusive HVP. Watch for any BaBar response.
- **ATLAS 3.5σ instanton-like excess.** It still has no look-elsewhere treatment. Narrow dark-shower portals fail to reach the rate, and broad ones spoil the charged-track window (Capolupo et al. [arXiv:2612.01255](https://arxiv.org/abs/2612.01255)). Lu's template-free test [arXiv:2612.04028](https://arxiv.org/abs/2612.04028) is uncalibrated.
- **LZ 248 keV event.** LZ's DD calibration [arXiv:2611.41671](https://arxiv.org/abs/2611.41671) finds fluctuations larger than models describe but is silent on the event. Rouzbehi et al. [arXiv:2612.04498](https://arxiv.org/abs/2612.04498) pursue a boosted-DM reading.
- **γ₅ discrepancy.** Usovitsch traces the disagreement with the published fermionic EW result to a γ₅ reading point that breaks the photon Ward identity. Watch for a response.
- **Toponium.** Huss et al. [arXiv:2612.00159](https://arxiv.org/abs/2612.00159) firm up the η_t baseline but do not address the pseudoscalar interference Djouadi et al. require.
- **Light-meson structure.**
  - Chen [arXiv:2611.40963](https://arxiv.org/abs/2611.40963) is the third argument against reading X(2370) as a glueball, after Kang (11-10) and Peng (11-19).
  - Klempt et al. [arXiv:2612.02392](https://arxiv.org/abs/2612.02392) find a 12% extra component in the η′ at 3.2σ from decays, rising to 4.0–6.5σ with transition form factors.
- **Extraordinary or anomalous claims to track.**
  - A bound dineutron ([arXiv:2612.01361](https://arxiv.org/abs/2612.01361)).
  - ¹²³Te $L_3/K<0.21$ against a prediction of ~358 ([arXiv:2612.07488](https://arxiv.org/abs/2612.07488)).
  - Super-K day–night asymmetry read as Earth-induced entanglement at 3.1σ ([arXiv:2612.05440](https://arxiv.org/abs/2612.05440)).

## Recurring references

- [arXiv:2611.41264](https://arxiv.org/abs/2611.41264): VEFR weight editing. Cited on 12-02 and relisted on 12-04.
- [arXiv:2611.41668](https://arxiv.org/abs/2611.41668): DiaGen, the reference deterministic gate.
- [arXiv:2612.01580](https://arxiv.org/abs/2612.01580): agent error log and the γ₅ issue.
- [arXiv:2611.38131](https://arxiv.org/abs/2611.38131) and [arXiv:2611.40953](https://arxiv.org/abs/2611.40953): coverage map and excess catalogue.
- [arXiv:2612.02076](https://arxiv.org/abs/2612.02076): the R(D\*) consistency analysis.
- [arXiv:2612.02650](https://arxiv.org/abs/2612.02650): inclusive R and the BESIII outlier.
- [arXiv:2612.04861](https://arxiv.org/abs/2612.04861) and [arXiv:2612.07392](https://arxiv.org/abs/2612.07392): the paired ²³Na axion searches.
- [arXiv:2612.02907](https://arxiv.org/abs/2612.02907): FCC-ee $H\to bs$, relisted on 12-04.
- [arXiv:2612.06399](https://arxiv.org/abs/2612.06399): unitarity pairing, a consistency check for future multi-loop RGE work.
