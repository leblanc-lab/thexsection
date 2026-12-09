# The Cross Section: rolling synthesis, week ending 2026-12-09

This week covered digests from 12-03 to 12-09. The field kept doing the same thing: auditing the inputs behind headline numbers rather than producing new headlines. Examples include phase-transition GW forecasts, axion sensitivity projections, the parameter degeneracies a Higgs factory must break, and HVP data sets. The clearest experimental turning point was the ²³Na axion-absorption window, excluded twice in three days by independent detectors. The two big single results were ATLAS's 4.3σ H→μμ, with a signal strength running high, and a sign flip at NLO in b-hadron lifetime theory. Several threads now carry explicit date anchors back to November, and those links are worth maintaining.

## Running themes

- **GW and phase-transition forecast fragility. Steady, now shifting toward fixes.**
  - **Scheme choices:** The list of scheme choices that move predictions keeps growing:
    - hard matching scale ([arXiv:2612.03636](https://arxiv.org/abs/2612.03636))
    - the earlier 10⁹ resummation spread
    - gauge dependence of the wall velocity even in LTE ([arXiv:2612.12486](https://arxiv.org/abs/2612.12486))
  - **Fixes and robust ingredients:** For the first time, entries arrive with fixes. Ou et al. supply a gauge-independent expansion. The kinetic-energy fraction proved robust under particle-number conservation ([arXiv:2612.07970](https://arxiv.org/abs/2612.07970)).
  - **PBHs are back:** Gouttenoire et al. ([arXiv:2612.13695](https://arxiv.org/abs/2612.13695)) find overclosure for β/H⋆ ≲ 5–8 near the EW scale. Full-GR SIGW spectra ([arXiv:2612.13329](https://arxiv.org/abs/2612.13329)) shift inferred PBH abundances by orders of magnitude.
- **Axion inputs and statistics. Heating.** Alongside the new ²³Na limits, the machinery that converts searches into reach is being revised:
  - $C_{a\gamma}^{\rm QCD}$ is 17–19% larger in magnitude ([arXiv:2612.06831](https://arxiv.org/abs/2612.06831)).
  - Stochastic-field statistics mean high-Q haloscopes overstate their scan rates by up to ~10× ([arXiv:2612.09413](https://arxiv.org/abs/2612.09413)).
  - A lattice-input review appeared ([arXiv:2612.10674](https://arxiv.org/abs/2612.10674)).
  - Expect published sensitivity curves to be redone.
- **What FCC-ee must beat. Heating.**
  - **Degeneracies:** New physics can be absorbed into fitted SM parameters ([arXiv:2612.04481](https://arxiv.org/abs/2612.04481)). This makes the $t\bar t$ threshold scan part of the new-physics case. Haisch ([arXiv:2612.08210](https://arxiv.org/abs/2612.08210)) caps new-physics shifts of the top width at a few percent, which only that same scan reaches.
  - **Theory floors:** The Z-pole luminosity error must improve to 0.0001% ([arXiv:2612.02862](https://arxiv.org/abs/2612.02862)). H→bb̄ is now known at O(αs⁴) ([arXiv:2612.09776](https://arxiv.org/abs/2612.09776)).
  - **Exotics:** The exotics case is strengthened by H→SUEP projections ([arXiv:2612.02682](https://arxiv.org/abs/2612.02682)).
- **Energy correlators as a medium probe. Heating.**
  - CMS's first Z-tagged PbPb correlator ([arXiv:2612.07686](https://arxiv.org/abs/2612.07686)) is modified in central collisions and the effect vanishes at small overlap. It is now the benchmark.
  - Two theory papers followed within two days: ν-correlators ([arXiv:2612.11915](https://arxiv.org/abs/2612.11915)) and N<1 correlators ([arXiv:2612.12024](https://arxiv.org/abs/2612.12024)). They note that model-to-model spreads are as large as model-to-pp differences, so the data have room to discriminate.
- **Verifier-gated LLM agents. Steady, now routine.** The propose-then-check pattern keeps appearing:
  - FeynFacet reproduced NLO $D_{LL}$ results three ways ([arXiv:2612.05480](https://arxiv.org/abs/2612.05480)).
  - CRAFTS ([arXiv:2612.12861](https://arxiv.org/abs/2612.12861)) passed 4/4 benchmark trials, against 0/40 for unaided agents.

## Turning points

- **²³Na axion window, twice.** NEON ([arXiv:2612.04846](https://arxiv.org/abs/2612.04846), [arXiv:2612.04861](https://arxiv.org/abs/2612.04861)) excluded $2.26\times10^{-6}$–$1.26\times10^{-2}$. SALE ([arXiv:2612.07392](https://arxiv.org/abs/2612.07392)) reproduced this almost edge for edge with a passive NaCl target. The window covers the regime where SN1987A bounds are disputed. Caveat: both rely on the same predicted stellar flux, so the agreement checks the instruments, not the astrophysics.
- **H→μμ evidence.** ATLAS Run 2+3 ([arXiv:2612.11444](https://arxiv.org/abs/2612.11444)) reports 4.3σ against 3.0σ expected, with μ = 1.45 ± 0.33. The measurement is still statistics-dominated.
- **B-lifetime sign flip.** QCD penguins and eye contractions reverse the sign of the NLO dimension-seven shift ([arXiv:2612.13055](https://arxiv.org/abs/2612.13055)). $\tau(B^+)/\tau(B_d)$ moves −1.04%. Matching inputs come from [arXiv:2612.11892](https://arxiv.org/abs/2612.11892). Lifetime fits will need updating.
- **Inclusive R localizes the HVP problem.** Boito et al. ([arXiv:2612.02650](https://arxiv.org/abs/2612.02650)) find $R_{uds}$ data mutually compatible and consistent with pQCD, except BESIII, which sits more than 3σ above the prediction.
- **Alignment ≠ entanglement.** Spin-summed angular distributions miss the antisymmetric part of the density matrix ([arXiv:2612.04428](https://arxiv.org/abs/2612.04428)). Entanglement claims now need the three-setting completion.
- **Loops without integrals.** Unitarity pairs mixings across loop orders, which yields three-loop SMEFT anomalous dimensions without evaluating integrals ([arXiv:2612.06399](https://arxiv.org/abs/2612.06399)). It also gives future RGE papers a free consistency check.

## Open questions

- **H→μμ signal strength:** Does μ ≈ 1.45 persist with more Run 3 luminosity?
- **LZ 248 keV nuclear recoil:**
  - Interpretations keep multiplying: boosted DM ([arXiv:2612.04498](https://arxiv.org/abs/2612.04498)), and inelastic scattering at 3.6σ local ([arXiv:2612.13677](https://arxiv.org/abs/2612.13677)).
  - Solar capture is still an unchecked cross-check.
  - The calibration-coverage argument ([arXiv:2612.10567](https://arxiv.org/abs/2612.10567)) bears on it directly.
- **KPW / SU(3)$_F$ in charm baryons:** A fit with all five topologies freed gives χ² = 31.6 for 3 dof, with ~80% of it from $\Xi_c^+\to\Delta^{++}K^-$ ([arXiv:2612.12761](https://arxiv.org/abs/2612.12761)). This stacks on November's 6.3σ overshoot in $\Xi_c^0\to pK^-$.
- **b-quark weak mixing angle:** Two-loop axial-singlet terms shift it by O(10⁻³) ([arXiv:2612.11294](https://arxiv.org/abs/2612.11294)). That is comparable to the LEP $A_{FB}^b$–SLD gap. It is unclear whether the LEP extractions already included these terms.
- **HVP exclusive vs. inclusive:** The BaBar ISR ππ internal disagreement (~8×10⁻¹⁰) and the BESIII inclusive excess remain unresolved.
- **ATLAS instanton-like 3.5σ excess:** There is still no look-elsewhere treatment. The proposed template-free test ([arXiv:2612.04028](https://arxiv.org/abs/2612.04028)) is uncalibrated.
- **H-dibaryon:** The lattice finds a bound state at $m_\pi/M_N=1/2$ ([arXiv:2612.06247](https://arxiv.org/abs/2612.06247)). Scattering data disfavour a molecule but allow a compact state ([arXiv:2612.09759](https://arxiv.org/abs/2612.09759)).
- **Subthreshold ⁹⁹ᵐTc:** The bound-dineutron explanation and the dark-baryon alternative ([arXiv:2612.09063](https://arxiv.org/abs/2612.09063)) both look strained.
- **ν–nucleus modeling bill:** It keeps growing:
  - Argon light fragments carry over 2% of the neutrino energy in more than 16% of CCQE events ([arXiv:2612.06601](https://arxiv.org/abs/2612.06601)).
  - The ¹²³Te $L_3/K$ ratio falls far below prediction ([arXiv:2612.07488](https://arxiv.org/abs/2612.07488)).

## Recurring references

These are the anchors that appeared in or were linked back to across multiple digests:

- [arXiv:2612.04846](https://arxiv.org/abs/2612.04846) / [arXiv:2612.04861](https://arxiv.org/abs/2612.04861) and [arXiv:2612.07392](https://arxiv.org/abs/2612.07392): the ²³Na axion pair.
- [arXiv:2612.04481](https://arxiv.org/abs/2612.04481): Tera-Z degeneracies, cited again by the top-width ceiling paper.
- [arXiv:2612.07686](https://arxiv.org/abs/2612.07686): the CMS PbPb correlator, the reference for later medium-correlator work.
- [arXiv:2612.06831](https://arxiv.org/abs/2612.06831): the $C_{a\gamma}$ shift that the next day's axion inputs built on.
- [arXiv:2612.06247](https://arxiv.org/abs/2612.06247): the lattice H-dibaryon, the foil for the scattering-data paper.
- [arXiv:2612.02907](https://arxiv.org/abs/2612.02907): FCC-ee $H\to bs$, which reappeared in a later listing.
- Mukaida et al. ([arXiv:2612.07872](https://arxiv.org/abs/2612.07872)): the vacuum-stability follow-up to the 11-25 objection to SM warm inflation.
