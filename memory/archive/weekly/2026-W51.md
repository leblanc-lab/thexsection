# The Cross Section — Rolling synthesis, week ending 2026-12-16

The week's main pattern was correction rather than discovery. Three dark-matter claims lost ground because their inputs were fixed, not because new data arrived: an atomic-physics error behind the MARVEL Migdal result, a morphology test against the Fermi 20 GeV excess, and a revised LZ efficiency curve. The neutrino-ordering headline rose to 3.8σ and was shown to be model-conditional two days later. Audits of statistical and ML tooling kept multiplying. Precision QCD/EW work for lepton colliders advanced steadily, and axion parameter space narrowed from the laboratory side.

## Running themes

- **Dark-matter anomalies deflated by inputs (heating).**
  - **MARVEL.** The 5σ Migdal claim used helium ionisation probabilities in place of hydrogen ones. The corrected prediction is 0.42 signal events against 6 observed, which undercuts the Migdal-extended sub-GeV limits as well.
  - **Fermi 20 GeV excess.** The excess is robust, but its morphology tracks the Fermi bubbles. Resonant annihilation is excluded in 43 of 45 halo fits.
  - **LZ230616.** A NEST re-simulation moves the event to 230 keV (68% range 216–258), down from 248 keV. Every recoil-energy interpretation since September inherits this shift. For endothermic inelastic DM, the 95% region now reaches δ≈190 keV, which eases the squeeze toward the kinematic wall.
  - **IRIS fit.** The agent-built fit (156 GeV Dirac state, 170 keV splitting, 2.9σ) predates the shift and skips the solar-capture cross-check.

- **Neutrino mass ordering (heating, volatile).**
  - The global fit through December 2026 gives Δχ²=14.1 for normal ordering (3.8σ). That is up from 1.9σ last month, and it beats JUNO's ~3σ standalone ceiling via cross-experiment agreement on |Δm²₃₁|.
  - In a 3+1 framework, reactors alone lose the ordering. Normal ordering survives below 2σ only with solar priors.
  - ν–nucleus modelling remains the named dominant systematic for long-baseline experiments. The NUTMEG generator raises DUNE-like 68% coverage from 13% to 72%.

- **Inference self-audit moves into tooling (steady, broadening).** This continues November's uncertainty audit.
  - The widely used L_Eff likelihood biases signal strength by 19% to 2×; L_MS is a drop-in fix.
  - q/g template fits miss a 50% quark mixture by 14 points after a generator change; known-composition control samples cut the error to ~1.5 points.
  - A kink test catches memorisation in GPT-style jet generators.
  - Bayesian evidence for Taiji phase-transition signals is unstable across sampling runs.
  - Weighting events by the discriminator beats cut-and-count with calibrated p-values.
  - Agentic physics now splits into two styles: deterministic verifier gates (IRIS) versus inspectable execution records (Phenomaton).

- **Lepton-collider precision and αs (steady).**
  - C-parameter predictions reached N⁴LL+O(αs³), two days after N³LL. The shoulder region at NNLL still misses Z-pole data.
  - Updated SCET thrust and heavy-jet-mass fits confirm the low αs that PDG dropped.
  - FCC-ee infrastructure accumulated: two-loop EW counterterms with NNLO H→bb̄, four-loop axial form factors, and SMEFT e⁺e⁻→γγ.
  - In HVP, a unitarity-based multichannel fit favours CMD-3 over KLOE. New SHERPA and radiative-return generators feed the generator-spread comparison.

- **Axions and ultralight fields (steady).**
  - Reactor ¹¹B* lines close the Turner window above SNO for pure proton coupling, and exclude the cosmological triangle for KSVZ and most DFSZ benchmarks.
  - Atmospheric-muon ALP production in ICARUS beats existing limits by >10× above the muon mass.
  - Superradiant-cloud transition lines give a deci-hertz GW background visible to DECIGO/BBO.

## Turning points
- The Migdal 5σ observation no longer stands as a Migdal signal.
- The 20 GeV excess stays, but the TeV-DM reading of it is effectively closed.
- LZ's event energy moved from 248 to 230 keV. Fits built on the published efficiency curve need redoing.
- Normal ordering hit 3.8σ, then was shown to rest on three-flavour assumptions.
- L_Eff was shown to be biased, with L_MS proposed as the replacement.
- The Turner window was closed in the lab for proton coupling.
- CMS reached B-factory precision on sin2β (0.711 ± 0.013 ± 0.009), consistent with Belle II and SM-like.

## Open questions
- What explains MARVEL's six events?
- Do LZ inelastic, IRIS and halo fits survive a redo at 230 keV with solar capture included?
- Does the 3.8σ ordering preference hold under sterile and non-standard extensions, and how much depends on the |Δm²₃₁| agreement? The θ₂₃ octant is still at only ~1σ.
- Does the unitarity argument favouring CMD-3 survive the authors' flagged formalism upgrades? The ππ/HVP tension stays live.
- Can the C-parameter shoulder miss be reconciled with the low-αs SCET fits?
- Birefringence (4.8σ CMB hint): radio galaxies give −0.3 ± 1.3°, which is consistent with both zero and the hint.
- Is X(2370) a glueball? An N_f=1 lattice result says yes, but as proof-of-concept against three recent arguments for a non-glueball reading.
- Is the narrow-resonance reading of Belle II's K⁺+invisible excess under strain from a nearby Belle limit 7× below the reference rate?
- The single-paper ALP-from-filaments claim (m_a≈3×10⁻¹⁴ eV) warrants skepticism and follow-up.

## Recurring references
- [arXiv:2612.14006](https://arxiv.org/abs/2612.14006): Migdal/MARVEL correction (Cox et al.)
- [arXiv:2612.15648](https://arxiv.org/abs/2612.15648), [arXiv:2612.15760](https://arxiv.org/abs/2612.15760): 20 GeV excess morphology; resonant-annihilation exclusion
- [arXiv:2612.25030](https://arxiv.org/abs/2612.25030): LZ efficiency and the 230 keV refit (Newstead et al.)
- [arXiv:2612.16001](https://arxiv.org/abs/2612.16001): IRIS agent-built LZ model
- [arXiv:2612.18488](https://arxiv.org/abs/2612.18488): 3.8σ global ordering fit (Beccaria et al.)
- [arXiv:2612.23152](https://arxiv.org/abs/2612.23152): 3+1 stress test of ordering (Gonzalez-Garcia et al.)
- [arXiv:2612.24810](https://arxiv.org/abs/2612.24810): NUTMEG ν–nucleus generator
- [arXiv:2612.17778](https://arxiv.org/abs/2612.17778): L_Eff bias and L_MS (Argüelles et al.)
- [arXiv:2612.15376](https://arxiv.org/abs/2612.15376), [arXiv:2612.25110](https://arxiv.org/abs/2612.25110), [arXiv:2612.24985](https://arxiv.org/abs/2612.24985): C-parameter N⁴LL; shoulder NNLL; SCET low-αs review
- [arXiv:2612.16594](https://arxiv.org/abs/2612.16594): two-loop EW counterterms (Chen et al.)
- [arXiv:2612.23117](https://arxiv.org/abs/2612.23117): multichannel pion form factor favouring CMD-3
- [arXiv:2612.18856](https://arxiv.org/abs/2612.18856): reactor closure of the Turner window
- [arXiv:2612.15107](https://arxiv.org/abs/2612.15107): CMS sin2β
