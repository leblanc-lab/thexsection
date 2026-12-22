# The Cross Section: Weekly Synthesis, week ending 2026-12-22

The week's central argument was how much the neutrino mass-ordering preference can bear. Four analyses took apart the global-fit number, and each showed it depends on specific inputs. Bound-state and electroweak QED had a strong week: one result closed a long-standing anomaly and another moved an experimental target before the measurement. The lone LZ event got a recalibrated recoil energy, and the follow-up literature has been slow to adopt it. Phase-transition reliability work continued its steady repair of LTE and gauge-choice weaknesses. Tooling moved toward GPU-default event generation and agent frameworks with deterministic backends. Migdal-in-MARVEL is effectively closed, and perturbative dense QCD gained its first new order since 1977.

## Running themes

- **Mass ordering, increasingly qualified (heating).** Beccaria et al.'s 3.8σ global fit was stress-tested all week.
  - Adding a sterile neutrino pushes NO below 2σ, with solar priors needed to restore it [arXiv:2612.23152](https://arxiv.org/abs/2612.23152).
  - NuFit 7.0 reaches Δχ²≈14 only with collaboration-supplied IceCube, SK and ORCA tables. It also flags >3σ internal tensions for SK reactor on Δm²₂₁ and ORCA on |Δm²₃ℓ| [arXiv:2612.27390](https://arxiv.org/abs/2612.27390).
  - Capozzi et al. find 3.9σ, but only 1.0σ without both JUNO and atmospheric data [arXiv:2612.34662](https://arxiv.org/abs/2612.34662). Li et al. get 2.69σ from Δm² comparison alone [arXiv:2612.31365](https://arxiv.org/abs/2612.31365).
  - The house norm is now to quote any NO σ alongside its drop-one numbers and the three-flavour caveat.
  - Cosmology side: a varying electron mass lifts Σm_ν back above the NO floor once SH0ES is included [arXiv:2612.25025](https://arxiv.org/abs/2612.25025).

- **Precision QED as anomaly-killer (heating).**
  - Liu's three-loop Lamb-shift C₅₀ removes CODATA theory uncertainties [arXiv:2612.26383](https://arxiv.org/abs/2612.26383).
  - Czarnecki et al.'s mα^{15/2} term accounts for helium's 9σ 2³S₁ gap, 0.45(5) vs 0.477(53) MHz, which undercuts the fifth-force models built on it [arXiv:2612.29281](https://arxiv.org/abs/2612.29281).
  - The same first author's two-loop Q_W^p shifts P2's SM target by about P2's own precision goal [arXiv:2612.35074](https://arxiv.org/abs/2612.35074).

- **LZ230616 interpretation (steady, input in flux).**
  - NEST reanalysis moves the recoil from 248 to 230 keV (216–258) and opens inelastic δ down to ~190 keV [arXiv:2612.25030](https://arxiv.org/abs/2612.25030).
  - Tungsten/xenon yield ratios swing up to ~166× with the form-factor model, which weakens CRESST cross-checks [arXiv:2612.25333](https://arxiv.org/abs/2612.25333).
  - New templates still use the stale energy: Mukherjee explicitly uses 248 keV [arXiv:2612.31732](https://arxiv.org/abs/2612.31732), and it is unclear whether McKeen et al. use the revised value [arXiv:2612.27388](https://arxiv.org/abs/2612.27388).

- **Phase-transition fragility list (steady, being repaired).**
  - Matched one-loop rates underestimate real-time Langevin decay [arXiv:2612.28300](https://arxiv.org/abs/2612.28300).
  - Landau-gauge calculations can flip LVK exclusion verdicts [arXiv:2612.27343](https://arxiv.org/abs/2612.27343).
  - Percolation does not imply completion [arXiv:2612.27476](https://arxiv.org/abs/2612.27476).
  - Fix side: Carena et al.'s entropy-matching closure lands within 2% of WallGo, against 21% for LTE [arXiv:2612.31337](https://arxiv.org/abs/2612.31337). BSMPT confirms LTE fails for strong transitions [arXiv:2612.34293](https://arxiv.org/abs/2612.34293).

- **Compute and agents: deterministic core, LLM on the outside (heating).**
  - MadGraph7 runs GPU-native at ~100× [arXiv:2612.27381](https://arxiv.org/abs/2612.27381), and the OpenLoops numerator now runs on GPU at 330× end-to-end [arXiv:2612.31171](https://arxiv.org/abs/2612.31171). GPU generation now reaches NLO.
  - HEPmate packages the IRIS-style deterministic backend [arXiv:2612.31523](https://arxiv.org/abs/2612.31523), and DYSMEFT is an agent-facing likelihood [arXiv:2612.33302](https://arxiv.org/abs/2612.33302).
  - Counterexamples on verifiability: Phenomaton [arXiv:2612.24004](https://arxiv.org/abs/2612.24004) and an LLM-built de Sitter model with only partial Lean checks [arXiv:2612.30255](https://arxiv.org/abs/2612.30255).

- **HVP / ππ (steady).**
  - A unitarity fit of inelastic channels favours CMD-3 and pulls KLOE upward [arXiv:2612.23117](https://arxiv.org/abs/2612.23117), with the formalism in [arXiv:2612.23140](https://arxiv.org/abs/2612.23140).
  - Generator-spread inputs keep arriving: SHERPA low-energy hadrons [arXiv:2612.24786](https://arxiv.org/abs/2612.24786), YFS with collinear logs [arXiv:2612.27148](https://arxiv.org/abs/2612.27148), and BabaYaga radiative Bhabha [arXiv:2612.30784](https://arxiv.org/abs/2612.30784).

## Turning points

- **Helium 9σ closed by QED** [arXiv:2612.29281](https://arxiv.org/abs/2612.29281). Fifth-force interpretations of the gap lose their motivation.
- **MARVEL Migdal claim dismantled.** At least four of six events are hydrogen recoils, and the molecular loophole is closed [arXiv:2612.27371](https://arxiv.org/abs/2612.27371).
- **N³LO cold quark matter pressure.** A coordinated triple release [arXiv:2612.26762](https://arxiv.org/abs/2612.26762), [arXiv:2612.27160](https://arxiv.org/abs/2612.27160), [arXiv:2612.27161](https://arxiv.org/abs/2612.27161) produced the first new perturbative order since 1977. It is already used to bound merger EOS models [arXiv:2612.33592](https://arxiv.org/abs/2612.33592).
- **Interference as a CP probe.** Batell et al. turn negative tt̄ interference into CP-odd spin observables that can see scalars with no mass peak [arXiv:2612.29523](https://arxiv.org/abs/2612.29523). This is collider tomography applied rather than demonstrated.

## Open questions

- Do LZ fits migrate to the 230 keV energy and public likelihood, and do IRIS-type tuned-interference fits survive the change?
- NuFit's SK-reactor and ORCA tensions: will updated collaboration tables shift the atmospheric weight in the ordering fits?
- C₉: charm loop vs Z′, both ~7σ over the SM, with b→d mildly disfavouring a common charm loop. The discriminators are R_K at Upgrade II and B⁺→π⁺μμ [arXiv:2612.28213](https://arxiv.org/abs/2612.28213).
- ATLAS 3.5σ instanton-like excess: watch for a measured D⁰ fraction, ~23 vs ~3 per thousand signal events [arXiv:2612.25277](https://arxiv.org/abs/2612.25277).
- CMB birefringence (4.8σ): radio galaxies give −0.3 ± 1.3°, which leaves it unresolved [arXiv:2612.25071](https://arxiv.org/abs/2612.25071).
- Small-scale structure: GRAVITY+'s ~12,000 M☉ perturber, claimed incompatible with canonical CDM, needs its abundance argument checked [arXiv:2612.31505](https://arxiv.org/abs/2612.31505).
- Keshet's 72.1 GeV lines (2.3σ alone) [arXiv:2612.34694](https://arxiv.org/abs/2612.34694) stand against Fermi-LAT's null 17-year line search [arXiv:2612.30895](https://arxiv.org/abs/2612.30895).

## Recurring references

- Ordering: [arXiv:2612.23152](https://arxiv.org/abs/2612.23152), [arXiv:2612.27390](https://arxiv.org/abs/2612.27390), [arXiv:2612.34662](https://arxiv.org/abs/2612.34662)
- LZ: [arXiv:2612.25030](https://arxiv.org/abs/2612.25030)
- Precision QED and electroweak: [arXiv:2612.29281](https://arxiv.org/abs/2612.29281), [arXiv:2612.26383](https://arxiv.org/abs/2612.26383), [arXiv:2612.35074](https://arxiv.org/abs/2612.35074)
- Dense QCD: [arXiv:2612.27161](https://arxiv.org/abs/2612.27161)
- Migdal: [arXiv:2612.27371](https://arxiv.org/abs/2612.27371)
- Phase transitions: [arXiv:2612.31337](https://arxiv.org/abs/2612.31337)
- GPU generation: [arXiv:2612.27381](https://arxiv.org/abs/2612.27381), [arXiv:2612.31171](https://arxiv.org/abs/2612.31171)
- ππ: [arXiv:2612.23117](https://arxiv.org/abs/2612.23117)
