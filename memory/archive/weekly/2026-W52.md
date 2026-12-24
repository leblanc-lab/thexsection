# The Cross Section: rolling synthesis, week ending 2026-12-24

The week split between infrastructure that closed long-standing gaps and headline numbers that came with more qualifications attached. Bound-state and electroweak precision theory resolved helium's 9σ anomaly and moved P2's Standard Model target before the experiment runs. Four-loop DGLAP and the two-loop six-point integral basis were completed. The neutrino mass-ordering preference, quoted at 3.8–3.9σ, was decomposed in three independent fits and is now best read as conditional. Two methods kept consolidating: LLM agents gated by deterministic code, and $t\bar t$ spin observables used as CP probes. MARVEL's Migdal claim lost a second independent check.

## Running themes

- **Mass ordering: conditional significance (heating up, by scrutiny).**
  - NuFit 7.0 ([arXiv:2612.27390](https://arxiv.org/abs/2612.27390)) reaches Δχ² = 14.2 only with collaboration-supplied IceCube, SK and ORCA χ² tables. It gets 2.1 without atmospheric data and 5.0 with its own IceCube analysis. It also flags >3σ internal tensions in SK reactor Δm²₂₁ and ORCA |Δm²₃ℓ|.
  - Capozzi et al. ([arXiv:2612.34662](https://arxiv.org/abs/2612.34662)) give a drop-one table: 3.9σ with all data, 2.7σ without JUNO, 2.0σ without atmospheric data, 1.0σ without both.
  - Li et al. ([arXiv:2612.31365](https://arxiv.org/abs/2612.31365)) compare |Δm²₃₁| against |Δm²₃₂| across experiments and find 2.69σ.
  - De Holanda et al. ([arXiv:2612.39111](https://arxiv.org/abs/2612.39111)) find JUNO excludes nothing below sin²θ₁₄ = 0.05 because of sterile "clones". This independently echoes the 12-16 stress test.
  - House line: quote drop-one numbers alongside the headline, and treat any result as three-flavour-conditional.

- **Precision QCD completion (heating up).**
  - Four-loop singlet splitting functions ([arXiv:2612.35710](https://arxiv.org/abs/2612.35710)) complete analytic four-loop evolution.
  - All nonplanar two-loop six-point masters ([arXiv:2612.39333](https://arxiv.org/abs/2612.39333)) complete the integral side of NNLO four-jet production. The amplitudes are next.
  - Supporting work: NNLO ZZ including mixed QCD–EW ([arXiv:2612.37615](https://arxiv.org/abs/2612.37615)), and NNLO heavy-quark fragmentation matching ([arXiv:2612.38700](https://arxiv.org/abs/2612.38700)).

- **Agents behind deterministic gates (heating up).**
  - Tools following the pattern: HEPmate ([arXiv:2612.31523](https://arxiv.org/abs/2612.31523)), DYSMEFT ([arXiv:2612.33302](https://arxiv.org/abs/2612.33302)), Auto-PWA ([arXiv:2612.37520](https://arxiv.org/abs/2612.37520), truth-level only) and PRAXIS ([arXiv:2612.35622](https://arxiv.org/abs/2612.35622)).
  - CANON helped build the bases for [arXiv:2612.39333](https://arxiv.org/abs/2612.39333). This is the first time the agent work has fed a result people will cite.
  - Counterexample: the de Sitter construction ([arXiv:2612.30255](https://arxiv.org/abs/2612.30255)) leaves stability to unverified EFT assumptions.

- **$t\bar t$ spin as a CP instrument (heating up).**
  - Batell et al. ([arXiv:2612.29523](https://arxiv.org/abs/2612.29523)) turn always-negative interference into a CP-odd polarization handle for heavy scalars, including ones with no mass peak.
  - Gonçalves et al. ([arXiv:2612.35682](https://arxiv.org/abs/2612.35682)) tighten the projected HL-LHC Higgs–top phase bound from 26° to 6°.
  - The toponium-vs-scalar argument continues via Matsuoka ([arXiv:2612.38623](https://arxiv.org/abs/2612.38623)).

- **Colour beyond leading colour, and GPU generators (steady build-out).**
  - Colour: a full-colour shower on IBM hardware ([arXiv:2612.35013](https://arxiv.org/abs/2612.35013)), with classical counterparts in [arXiv:2612.35011](https://arxiv.org/abs/2612.35011) and [arXiv:2612.37262](https://arxiv.org/abs/2612.37262).
  - GPUs: MadGraph7 ([arXiv:2612.27381](https://arxiv.org/abs/2612.27381)) is about 100× faster at LO multi-jet. The OpenLoops port to Pepper ([arXiv:2612.31171](https://arxiv.org/abs/2612.31171)) takes the GPU approach to one loop, at 330× end to end, though tensor reduction is still off-GPU.

- **Phase-transition fragility (steady; partial fixes).**
  - Matched one-loop rates underestimate real-time Langevin decay rates ([arXiv:2612.28300](https://arxiv.org/abs/2612.28300)).
  - Landau-gauge calculations can flip LVK exclusion verdicts ([arXiv:2612.27343](https://arxiv.org/abs/2612.27343)).
  - The entropy-matching wall-velocity closure gets within a median 2% of WallGo, against 21% for LTE ([arXiv:2612.31337](https://arxiv.org/abs/2612.31337)). LTE also fails for strong transitions in BSMPT ([arXiv:2612.34293](https://arxiv.org/abs/2612.34293)).

## Turning points

- **Helium 2³S₁ gap closed by QED** ([arXiv:2612.29281](https://arxiv.org/abs/2612.29281)). The new mα^{15/2} term and partners give 0.45(5) MHz against a 0.477(53) MHz gap. This is bad news for fifth-force models built on that gap.
- **P2's SM target moved** ([arXiv:2612.35074](https://arxiv.org/abs/2612.35074)). Q_W^p = 0.0712, with two-loop terms adding 1.2×10⁻³, roughly P2's 1.8% precision goal. Low-Q² sin²θ_W comparisons should use the new value.
- **MARVEL Migdal claim effectively dead** ([arXiv:2612.27371](https://arxiv.org/abs/2612.27371)). At least four of six events are hydrogen recoils, and the molecular loophole is closed.
- **DGLAP four-loop closed; six-parton two-loop integral basis closed** ([arXiv:2612.35710](https://arxiv.org/abs/2612.35710), [arXiv:2612.39333](https://arxiv.org/abs/2612.39333)).

## Open questions

- **Ordering after external tables.** Will collaborations release likelihoods that let fits reproduce ~14 Δχ² independently? Watch for 3+1 fits that include atmospheric data.
- **LZ inelastic templates.** Papers still evaluate at 248 keV ([arXiv:2612.31732](https://arxiv.org/abs/2612.31732)), and McKeen et al. ([arXiv:2612.27388](https://arxiv.org/abs/2612.27388)) don't state which recoil energy they use. The revised NEST value is 230 keV. Track which papers update.
- **C₉: charm loop vs Z′.** Both beat the SM by ~7σ ([arXiv:2612.28213](https://arxiv.org/abs/2612.28213)). b→d data mildly disfavour a common charm loop. R_K at Upgrade II is the stated ~6σ discriminator.
- **HVP and CMD-3.** Dropping CMD-3 shifts $a_\mu^{\pi\pi}$ by −11.5×10⁻¹⁰ ([arXiv:2612.37673](https://arxiv.org/abs/2612.37673)). Read alongside the prior week's unitarity argument favouring CMD-3.
- **Small-scale DM claims.** GRAVITY+'s ~12,000 M☉ perturber is claimed incompatible with CDM ([arXiv:2612.31505](https://arxiv.org/abs/2612.31505)), and its abundance argument needs checking. Keshet's 72.1 GeV line ([arXiv:2612.34694](https://arxiv.org/abs/2612.34694)) is 2.3σ standalone, against Fermi-LAT's null 17-year search ([arXiv:2612.30895](https://arxiv.org/abs/2612.30895)).
- **SMEFT diboson fits.** EW Sudakov logs on the SMEFT terms weaken projected limits by up to ~80% ([arXiv:2612.37360](https://arxiv.org/abs/2612.37360)). Watch whether published EFT combinations adopt them.

## Recurring references

- Ordering: [arXiv:2612.27390](https://arxiv.org/abs/2612.27390), [arXiv:2612.34662](https://arxiv.org/abs/2612.34662), [arXiv:2612.39111](https://arxiv.org/abs/2612.39111)
- Bound-state and electroweak precision: [arXiv:2612.29281](https://arxiv.org/abs/2612.29281), [arXiv:2612.35074](https://arxiv.org/abs/2612.35074)
- QCD completion: [arXiv:2612.35710](https://arxiv.org/abs/2612.35710), [arXiv:2612.39333](https://arxiv.org/abs/2612.39333)
- $t\bar t$ CP: [arXiv:2612.29523](https://arxiv.org/abs/2612.29523), [arXiv:2612.35682](https://arxiv.org/abs/2612.35682)
- Agent infrastructure: [arXiv:2612.31523](https://arxiv.org/abs/2612.31523), [arXiv:2612.33302](https://arxiv.org/abs/2612.33302)
- Full colour: [arXiv:2612.35013](https://arxiv.org/abs/2612.35013)
- GPU generation: [arXiv:2612.27381](https://arxiv.org/abs/2612.27381), [arXiv:2612.31171](https://arxiv.org/abs/2612.31171)
- Wall velocity: [arXiv:2612.31337](https://arxiv.org/abs/2612.31337)
- Flavour: [arXiv:2612.28213](https://arxiv.org/abs/2612.28213)
- Dark matter direct detection: [arXiv:2612.27371](https://arxiv.org/abs/2612.27371), [arXiv:2612.27388](https://arxiv.org/abs/2612.27388)
