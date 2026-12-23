# The Cross Section: rolling synthesis, week ending 2026-12-23

Precision calculations dominated the week. Higher-order QED and EW terms closed helium's 9σ gap and moved P2's target before the experiment runs. Four-loop QCD reached both cold quark matter and the full DGLAP kernels. Neutrino mass ordering fits kept citing roughly 4σ while their own ablations showed how conditional that number is. Two method threads became routine: $t\bar t$ spin tomography is now a search tool, and LLM agents are being boxed behind deterministic backends. Two anomaly threads lost ground: MARVEL's Migdal claim and a claimed ππ tetraquark.

## Running themes

- **Bound-state and electroweak precision (heating).** Liu's three-loop C₅₀ Lamb-shift coefficient [arXiv:2612.26383](https://arxiv.org/abs/2612.26383) removes CODATA's H and He⁺ theory uncertainties. Czarnecki et al. then closed helium's 9σ gap with an mα^{15/2} term [arXiv:2612.29281](https://arxiv.org/abs/2612.29281). The same group computed the two-loop proton weak charge, Q_W^p = 0.0712 ± 0.0005 ± 0.0006 [arXiv:2612.35074](https://arxiv.org/abs/2612.35074). That shift is about the size of P2's 1.8% goal. The pattern this week: anomalies treated as new-physics hints have turned out to be missing SM terms.
- **Four-loop QCD (heating).** Three coordinated papers gave the N³LO pressure of cold quark matter, the first new order since 1977: [arXiv:2612.26762](https://arxiv.org/abs/2612.26762), [arXiv:2612.27160](https://arxiv.org/abs/2612.27160) and [arXiv:2612.27161](https://arxiv.org/abs/2612.27161). Within days, Mroczek used it [arXiv:2612.33592](https://arxiv.org/abs/2612.33592) to show that nine hadronic merger EOS models sit too low at T = 100 MeV. Gehrmann et al.'s four-loop singlet splitting functions [arXiv:2612.35710](https://arxiv.org/abs/2612.35710) complete four-loop evolution. Diboson NNLO (ZZ mixed QCD–EW, isolated diphotons) continued alongside.
- **Mass ordering: the number holds, the basis narrows (steady, increasingly caveated).** NuFit 7.0 [arXiv:2612.27390](https://arxiv.org/abs/2612.27390) gives Δχ² = 2.1 without atmospheric data, 5.0 with its own IceCube analysis, and 14.2 only with collaboration-supplied χ² tables. Capozzi et al. [arXiv:2612.34662](https://arxiv.org/abs/2612.34662) find 3.9σ, falling to 2.7σ without JUNO, 2.0σ without atmospheric data, and 1.0σ without both. Li et al. [arXiv:2612.31365](https://arxiv.org/abs/2612.31365) get 2.69σ from Δm² comparisons alone. All of these fits assume three flavours, so the 12-16 sterile stress test still applies.
- **Spin tomography doing physics (heating).** Batell et al. [arXiv:2612.29523](https://arxiv.org/abs/2612.29523) turn always-negative scalar–$gg\to t\bar t$ interference into a CP-odd polarization observable that reaches scalars with no mass peak. Gonçalves et al. [arXiv:2612.35682](https://arxiv.org/abs/2612.35682) use the same move to tighten the HL-LHC Higgs–top CP phase bound from 26° to 6°. Unbinned spin-density tooling [arXiv:2612.27204](https://arxiv.org/abs/2612.27204) supports both.
- **Generators: GPUs and full colour (heating).** MadGraph7 [arXiv:2612.27381](https://arxiv.org/abs/2612.27381) runs about 100× faster at LO, and the OpenLoops port to Pepper [arXiv:2612.31171](https://arxiv.org/abs/2612.31171) gains 330× end to end, extending the GPU-default bet to one loop. On colour, Araz et al. ran a full-colour shower on IBM hardware [arXiv:2612.35013](https://arxiv.org/abs/2612.35013). Plätzer et al. [arXiv:2612.35011](https://arxiv.org/abs/2612.35011) and Haag et al. [arXiv:2612.37262](https://arxiv.org/abs/2612.37262) supplied the classical counterparts.
- **Agents behind deterministic gates (steady, consolidating).** HEPmate [arXiv:2612.31523](https://arxiv.org/abs/2612.31523), DYSMEFT [arXiv:2612.33302](https://arxiv.org/abs/2612.33302), Auto-PWA [arXiv:2612.37520](https://arxiv.org/abs/2612.37520) and PRAXIS [arXiv:2612.35622](https://arxiv.org/abs/2612.35622) all follow IRIS's pattern: the LLM proposes and code computes. The counterexample is an LLM-built de Sitter model [arXiv:2612.30255](https://arxiv.org/abs/2612.30255) whose stability is not machine-verified.
- **Phase-transition fragility (steady).** Matched one-loop rates underestimate Langevin decay [arXiv:2612.28300](https://arxiv.org/abs/2612.28300), and Landau-gauge calculations can flip LVK exclusions [arXiv:2612.27343](https://arxiv.org/abs/2612.27343). There is partial relief: an entropy-matching closure [arXiv:2612.31337](https://arxiv.org/abs/2612.31337) lands within a median 2% of WallGo, against 21% for LTE.

## Turning points

- The helium 2³S₁ gap is explained by QED, a 0.45(5) MHz shift against 0.477(53) MHz observed. Electron–electron fifth-force models built on the gap lose their motivation.
- MARVEL Migdal: Esposito et al. [arXiv:2612.27371](https://arxiv.org/abs/2612.27371) find that at least four of six events are hydrogen recoils, closing the molecular loophole Cox et al. left open.
- Four-loop DGLAP is complete with [arXiv:2612.35710](https://arxiv.org/abs/2612.35710).
- The claimed 2 GeV ππ tetraquark is an Olsson-sum-rule artefact [arXiv:2612.36064](https://arxiv.org/abs/2612.36064).
- Fermi-LAT's 17-year line/box search [arXiv:2612.30895](https://arxiv.org/abs/2612.30895) is null, with limits up to two orders of magnitude better below 10 GeV.

## Open questions

- **ATLAS 3.5σ instanton-like excess.** Watch for ATLAS measuring the D⁰→Kπ fraction per thousand signal events, ~23 versus ~3 [arXiv:2612.25277](https://arxiv.org/abs/2612.25277).
- **LZ event.** Inelastic fits mostly survive solar annihilation [arXiv:2612.27388](https://arxiv.org/abs/2612.27388), or evade solar capture outright as ≳100 TeV higgsinos [arXiv:2612.28640](https://arxiv.org/abs/2612.28640). Mukherjee [arXiv:2612.31732](https://arxiv.org/abs/2612.31732) still uses 248 keV rather than the NEST-revised 230 keV. Tungsten cross-checks carry a ~166× form-factor ambiguity [arXiv:2612.25333](https://arxiv.org/abs/2612.25333).
- **C₉.** A charm loop and a Z′ both beat the SM by ~7σ [arXiv:2612.28213](https://arxiv.org/abs/2612.28213). R_K at Upgrade II would separate them at ~6σ.
- **HVP.** Dropping CMD-3 shifts a_μ^ππ by −11.5×10⁻¹⁰ [arXiv:2612.37673](https://arxiv.org/abs/2612.37673). Radiative Bhabha has now been added to BabaYaga [arXiv:2612.30784](https://arxiv.org/abs/2612.30784), and the YFS LL fix [arXiv:2612.27148](https://arxiv.org/abs/2612.27148) bears on the generator spread.
- **Small-scale DM.** GRAVITY+ [arXiv:2612.31505](https://arxiv.org/abs/2612.31505) calls its ~12,000 M☉ perturber incompatible with canonical CDM; its abundance argument needs scrutiny. Keshet's 72.1 GeV triad [arXiv:2612.34694](https://arxiv.org/abs/2612.34694) is 2.3σ alone and sits against Fermi-LAT's null result.
- **X(2370) glueball reading.** The test is S+P-wave dominance in decays [arXiv:2612.26702](https://arxiv.org/abs/2612.26702).
- **EFT fits.** EW Sudakov logs in SMEFT weaken projected WW/WZ limits by up to ~80% [arXiv:2612.37360](https://arxiv.org/abs/2612.37360). Dimension-8 operators degrade the C_H constraint 15–20× [arXiv:2612.35263](https://arxiv.org/abs/2612.35263).

## Recurring references

- [arXiv:2612.27390](https://arxiv.org/abs/2612.27390): NuFit 7.0, the ordering baseline.
- [arXiv:2612.34662](https://arxiv.org/abs/2612.34662): the drop-one ordering table.
- [arXiv:2612.29281](https://arxiv.org/abs/2612.29281): helium closure.
- [arXiv:2612.26383](https://arxiv.org/abs/2612.26383): C₅₀ Lamb shift.
- [arXiv:2612.35074](https://arxiv.org/abs/2612.35074): Q_W^p for P2.
- [arXiv:2612.27161](https://arxiv.org/abs/2612.27161): the N³LO pressure EOS studies will use.
- [arXiv:2612.35710](https://arxiv.org/abs/2612.35710): four-loop splitting functions.
- [arXiv:2612.29523](https://arxiv.org/abs/2612.29523): interference as a CP signal.
- [arXiv:2612.35013](https://arxiv.org/abs/2612.35013): quantum full-colour shower.
- [arXiv:2612.27381](https://arxiv.org/abs/2612.27381): MadGraph7.
- [arXiv:2612.31523](https://arxiv.org/abs/2612.31523): HEPmate.
- [arXiv:2612.27354](https://arxiv.org/abs/2612.27354): vector superradiance limits, corroborated by [arXiv:2612.37309](https://arxiv.org/abs/2612.37309).
