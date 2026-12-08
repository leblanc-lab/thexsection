# The Cross Section: rolling synthesis, week ending 2026-12-08

This week (12-02 to 12-08) the field spent more effort testing its existing claims than producing new signals. BaBar disagreed with itself for the second time in a month, now on R(D*). The ²³Na axion window was excluded by two independent instruments within three days. The FCC-ee case shifted from projected reach toward identifying what only a Higgs factory can break, such as degeneracies, the top threshold, and the b-quark weak mixing angle. Agent-assisted calculation settled into one standard design: an LLM proposes, and deterministic code checks the result. The week closed with ATLAS H→μμ evidence at 4.3σ, with a signal strength running high.

## Running themes

- **Flavor and HVP inputs under internal-consistency audit (heating).** Serao et al. [arXiv:2612.02076](https://arxiv.org/abs/2612.02076) find BaBar's two R(D*) tags differ by χ²≈18/2 dof. Adding the semileptonic tag halves the preferred enhancement, from 13.6% to 6.4%, and both dispersion models then include the SM. This follows BaBar's ISR ππ split (~8×10⁻¹⁰) that hangs over HVP. On the inclusive side, Boito et al. [arXiv:2612.02650](https://arxiv.org/abs/2612.02650) find the R_uds data mutually compatible and in agreement with pQCD, with BESIII as the lone outlier at >3σ high. Dong et al. [arXiv:2612.03725](https://arxiv.org/abs/2612.03725) and Chen et al. [arXiv:2612.04216](https://arxiv.org/abs/2612.04216) (NNLO π⁰ TFF for HLbL) supply new inputs.
- **Axions: ²³Na results, plus a revision of the input chain (heating).** Two independent detectors excluded the same ²³Na window (see Turning points). Li et al. [arXiv:2612.06831](https://arxiv.org/abs/2612.06831) find C_aγ is 17–19% larger in magnitude than isospin-symmetric fits, and Bonanno [arXiv:2612.10674](https://arxiv.org/abs/2612.10674) reviews the lattice inputs behind these projections.
- **The Higgs-factory case built on breaking degeneracies (heating).** Greljo et al. [arXiv:2612.04481](https://arxiv.org/abs/2612.04481) show that new physics can be absorbed into the fitted m_t, α_s, or α_em at Tera-Z, and that dropping the tt̄ threshold run costs up to 3× in mass reach. Haisch [arXiv:2612.08210](https://arxiv.org/abs/2612.08210) caps new-physics shifts of the top width at ~2–6%, a level only that same threshold scan reaches. Ward [arXiv:2612.02862](https://arxiv.org/abs/2612.02862) puts the required Z-pole luminosity theory error at 0.0001%. Sensitivity studies continued with Senol et al. [arXiv:2612.02682](https://arxiv.org/abs/2612.02682) (H→SUEP) and Desai et al. [arXiv:2612.02907](https://arxiv.org/abs/2612.02907) (H→bs).
- **Verifier-gated agents (steady, becoming standard).** Usovitsch [arXiv:2612.01580](https://arxiv.org/abs/2612.01580) completed a two-loop EW hard function with an LLM agent and documents which agent errors validation caught. flavorSU [arXiv:2612.00923](https://arxiv.org/abs/2612.00923) pairs an LLM planner with deterministic tensor algebra. FeynFacet in Jäger et al. [arXiv:2612.05480](https://arxiv.org/abs/2612.05480) reproduced NLO D_LL three ways. All follow the same pattern as CANON and DiaGen from earlier in the week.
- **Identifiability audits (steady, carried over from November).** Chen et al. [arXiv:2612.04428](https://arxiv.org/abs/2612.04428) show that spin-alignment data alone generally cannot certify entanglement. Zhang [arXiv:2612.05979](https://arxiv.org/abs/2612.05979) and Hilgenberg et al. [arXiv:2612.05283](https://arxiv.org/abs/2612.05283) identify further degeneracies. Cloët et al. [arXiv:2612.00206](https://arxiv.org/abs/2612.00206) is the third GPD-identifiability paper in a week, after Čuić and Yu.
- **Fragile GW forecasts (steady).** Kersten et al. [arXiv:2612.03636](https://arxiv.org/abs/2612.03636) add matching-scale dependence to November's list of fragilities. Heikinheimo et al. [arXiv:2612.07970](https://arxiv.org/abs/2612.07970) find one robust ingredient: the kinetic energy fraction barely moves.

## Turning points

- **Evidence for H→μμ.** ATLAS [arXiv:2612.11444](https://arxiv.org/abs/2612.11444) reaches 4.3σ (3.0σ expected) with μ = 1.45 ± 0.33. The measurement is still statistics-dominated, so it is evidence for a second-generation Yukawa rather than a precise measurement of one.
- **²³Na axion window confirmed by two instruments.** NEON ([arXiv:2612.04846](https://arxiv.org/abs/2612.04846), [arXiv:2612.04861](https://arxiv.org/abs/2612.04861)) excludes it using NaI(Tl) crystals as both target and detector. SALE [arXiv:2612.07392](https://arxiv.org/abs/2612.07392) reproduces the window almost edge for edge with a passive NaCl target and a separate germanium readout. Together they cover the trapping regime without relying on SN1987A. Both use the same predicted galactic flux, so the agreement checks the instruments, not the astrophysics.
- **Haloscope projections overstated.** Kim et al. [arXiv:2612.09413](https://arxiv.org/abs/2612.09413) show that the required SNR rises from ~5 to ~90 for a single measurement of a stochastic axion field. The standard estimate overstates high-Q scan rates by up to ~10×, so sensitivity projections should be redone.
- **Three-loop running without loop integrals.** Bresciani et al. [arXiv:2612.06399](https://arxiv.org/abs/2612.06399) use unitarity to pair one-loop and multi-loop SMEFT mixings. This gives any future multi-loop RGE paper a consistency check it can apply without computing anything.

## Open questions

- **ATLAS 3.5σ instanton-like excess.** It still has no look-elsewhere treatment. Capolupo et al. [arXiv:2612.01255](https://arxiv.org/abs/2612.01255) find dark-shower portals strained, and Lu [arXiv:2612.04028](https://arxiv.org/abs/2612.04028) proposes a test without calibrated sensitivity.
- **H→μμ signal strength.** Watch whether μ ≈ 1.45 drifts toward 1 with more Run 3 luminosity.
- **Heavy-quark A_FB and the b-quark weak mixing angle.** Pati et al. [arXiv:2612.11294](https://arxiv.org/abs/2612.11294) find an O(10⁻³) shift in sin²θ_eff^b, comparable to the ~1.2×10⁻³ LEP–SLD gap that DELPHI open data reopened on 11-30. It is unclear whether the LEP extractions already include this term. Liao et al. [arXiv:2612.01431](https://arxiv.org/abs/2612.01431) offer an FCC-ee route to the question.
- **BaBar's internal consistency.** Two splits in one month (ISR ππ, then R(D*) tags). Watch for a collaboration response.
- **Bound dineutron from sub-threshold ⁹⁹ᵐTc.** Eggimann et al. [arXiv:2612.01361](https://arxiv.org/abs/2612.01361) make an extraordinary claim. Serao [arXiv:2612.09063](https://arxiv.org/abs/2612.09063) offers a dark-baryon alternative that also looks strained.
- **The H dibaryon.** Detmold et al. [arXiv:2612.06247](https://arxiv.org/abs/2612.06247) find a lattice bound state at m_π/M_N=1/2. Nam et al. [arXiv:2612.09759](https://arxiv.org/abs/2612.09759) disfavor a molecular H but leave room for a narrow compact state.
- **The LZ 248 keV event.** It remains open. Related work: Rouzbehi et al. [arXiv:2612.04498](https://arxiv.org/abs/2612.04498) and Li et al. [arXiv:2612.10567](https://arxiv.org/abs/2612.10567) on xenon calibration coverage.
- **Smaller threads.**
  - Usovitsch's γ₅ point disputes a published fermionic result.
  - Klempt et al.'s 12% extra η′ component [arXiv:2612.02392](https://arxiv.org/abs/2612.02392).
  - Huss et al.'s η_t baseline [arXiv:2612.00159](https://arxiv.org/abs/2612.00159) omits the pseudoscalar interference that toponium-plus-A fits must include.

## Recurring references

These papers were cited across multiple days:

- [arXiv:2612.04846](https://arxiv.org/abs/2612.04846) / [arXiv:2612.04861](https://arxiv.org/abs/2612.04861): NEON ²³Na axions, the benchmark for SALE.
- [arXiv:2612.04481](https://arxiv.org/abs/2612.04481): Greljo et al., Tera-Z degeneracies and the case for the top threshold scan.
- [arXiv:2612.06831](https://arxiv.org/abs/2612.06831): Li et al., C_aγ shift feeding haloscope projections.
- [arXiv:2612.02907](https://arxiv.org/abs/2612.02907): Desai et al., H→bs at FCC-ee.
- [arXiv:2612.01361](https://arxiv.org/abs/2612.01361): the dineutron claim, followed up by [arXiv:2612.09063](https://arxiv.org/abs/2612.09063).
- [arXiv:2612.06247](https://arxiv.org/abs/2612.06247): the lattice H-dibaryon, the foil for [arXiv:2612.09759](https://arxiv.org/abs/2612.09759).
- [arXiv:2611.41264](https://arxiv.org/abs/2611.41264): Maier et al. VEFR, the weight-editing line carried into generator systematics by Bal et al. [arXiv:2612.00181](https://arxiv.org/abs/2612.00181).
- [arXiv:2612.02076](https://arxiv.org/abs/2612.02076): Serao et al., the reference to read before quoting any R(D*) significance.
