# The Cross Section: rolling synthesis, week ending 2026-12-21

This week the field kept re-examining its own headline numbers. The 3.8σ normal-ordering claim was taken apart by input source. The lone LZ event's recoil energy was revised downward. Two long-standing precision puzzles, helium's 9σ gap and MARVEL's Migdal claim, moved toward conventional explanations. Infrastructure advanced quickly in parallel: GPU event generation reached the one-loop layer, and cold quark matter gained its first new perturbative order since 1977. The dominant mood is consolidation. Anomalies are being stress-tested rather than multiplied.

## Running themes

**Neutrino mass ordering: the confidence behind 3.8σ is cooling.** Beccaria et al.'s 3.8σ global fit now carries two conditions.
- Adding a sterile neutrino drops normal ordering below 2σ. Reactors alone lose the ordering, and only solar/MSW priors restore it ([arXiv:2612.23152](https://arxiv.org/abs/2612.23152)).
- NuFit 7.0 ([arXiv:2612.27390](https://arxiv.org/abs/2612.27390)) gets Δχ² = 2.1 without atmospheric data and 5.0 with its own IceCube analysis. It reaches 14.2 only with collaboration-supplied IceCube, SK and ORCA χ² tables. It also flags >3σ internal tensions: SK reactor data on Δm²₂₁, and ORCA on |Δm²₃ℓ|.
- On the cosmology side, a varying electron mass lifts Σmν back above the normal-ordering floor once SH0ES is included ([arXiv:2612.25025](https://arxiv.org/abs/2612.25025)).

Future digests should treat any quoted ordering σ as input-dependent.

**LZ230616: the ground shifted under interpretations, and this thread is heating up.** NEST simulation shows that the published efficiency curve rolls off too fast at the upper edge. The most likely recoil is 230 keV (68%: 216–258), not 248 ([arXiv:2612.25030](https://arxiv.org/abs/2612.25030)). For 1 TeV endothermic inelastic DM, δ now extends to ≈190 keV. The tungsten-to-xenon yield ratio can swing ~166× with the form-factor model, which undercuts CRESST cross-checks of tuned-interference fits ([arXiv:2612.25333](https://arxiv.org/abs/2612.25333)). New model templates followed:
- a neutrino-mass-linked inelastic model that survives solar annihilation ([arXiv:2612.27388](https://arxiv.org/abs/2612.27388))
- ≳100 TeV higgsinos that evade solar capture ([arXiv:2612.28640](https://arxiv.org/abs/2612.28640))

**HVP and the ππ dispute: steady.** A unitarity-based joint fit of inelastic channels favours CMD-3 and pulls KLOE upward ([arXiv:2612.23117](https://arxiv.org/abs/2612.23117); formalism [arXiv:2612.23140](https://arxiv.org/abs/2612.23140)). The authors flag that the formalism still needs upgrades. Radiative-return generator work accumulated as entries in the generator-spread comparison:
- SHERPA exclusive hadrons ([arXiv:2612.24786](https://arxiv.org/abs/2612.24786))
- YFS collinear logs ([arXiv:2612.27148](https://arxiv.org/abs/2612.27148))
- BabaYaga radiative Bhabha ([arXiv:2612.30784](https://arxiv.org/abs/2612.30784))

**GPU-native generation: heating up.** MadGraph7 runs on GPUs and vector CPUs with neural importance sampling, about 100× faster at LO multi-jet ([arXiv:2612.27381](https://arxiv.org/abs/2612.27381)). Three days later, OpenLoops numerators ran in Pepper at 330× end-to-end, with tensor reduction still on the CPU ([arXiv:2612.31171](https://arxiv.org/abs/2612.31171)). MAGI targets Geant4 transport, with speed-ups up to 247× and a 7% deficit for decay chains ([arXiv:2612.30880](https://arxiv.org/abs/2612.30880)).

**First-order phase transitions: steady, with the fragility list both growing and being patched.**
- Matched one-loop rates underestimate the magnitude of real-time decay ([arXiv:2612.28300](https://arxiv.org/abs/2612.28300)).
- Landau-gauge calculations can flip LVK exclusions ([arXiv:2612.27343](https://arxiv.org/abs/2612.27343)).
- Apparent percolation need not mean completion ([arXiv:2612.27476](https://arxiv.org/abs/2612.27476)).
- On the fix side, an entropy-flux closure gets within a median 2% of WallGo, versus 21% for LTE ([arXiv:2612.31337](https://arxiv.org/abs/2612.31337)).

**Collider quantum tomography: shifting from demonstration to use.**
- Unbinned per-event spin-density matrices ([arXiv:2612.27204](https://arxiv.org/abs/2612.27204))
- τ-pair process tomography with unsuppressed dipoles ([arXiv:2612.28493](https://arxiv.org/abs/2612.28493))
- Batell et al. ([arXiv:2612.29523](https://arxiv.org/abs/2612.29523)), who turn tt̄ signal–background interference into a CP-odd polarization observable that reaches scalars with no mass peak

## Turning points

- **Helium 2³S₁ 9σ gap closed by QED.** An mα^{15/2} term and its partners shift ⁴He by 0.45(5) MHz, against an observed gap of 0.477(53) MHz ([arXiv:2612.29281](https://arxiv.org/abs/2612.29281)). This is bad news for fifth-force models built on the gap. It follows the three-loop C₅₀ Lamb-shift result, which removes CODATA theory uncertainties ([arXiv:2612.26383](https://arxiv.org/abs/2612.26383)).
- **MARVEL Migdal claim dismantled.** At least four of the six events are hydrogen recoils, and the molecular loophole is closed ([arXiv:2612.27371](https://arxiv.org/abs/2612.27371)).
- **N³LO cold quark-matter pressure.** A coordinated three-paper release ([arXiv:2612.26762](https://arxiv.org/abs/2612.26762), [arXiv:2612.27160](https://arxiv.org/abs/2612.27160), [arXiv:2612.27161](https://arxiv.org/abs/2612.27161)) produced the first new order since 1977. Gorda et al. ([arXiv:2612.27161](https://arxiv.org/abs/2612.27161)) is the version with an error estimate that EOS studies will use.
- **LZ recoil revision** ([arXiv:2612.25030](https://arxiv.org/abs/2612.25030)). Every recoil-energy fit since September inherits the shift.

## Open questions

- Will LZ interpretations be redone at 230 keV with the public likelihood? It is unclear whether [arXiv:2612.27388](https://arxiv.org/abs/2612.27388) used the revised value.
- Can the ordering preference survive without external atmospheric χ² tables, and will the ORCA and SK tensions resolve?
- **C₉: charm loop or Z′?** Both beat the SM by ~7σ in a joint b→s/b→d fit ([arXiv:2612.28213](https://arxiv.org/abs/2612.28213)). B⁺→π⁺μμ mildly disfavours a common charm loop, and R_K at Upgrade II would separate the two at ~6σ.
- **ATLAS 3.5σ instanton-like excess.** The proposed discriminator is the D⁰→Kπ fraction: ~23 versus ~3 per thousand signal events ([arXiv:2612.25277](https://arxiv.org/abs/2612.25277)). The question is whether ATLAS measures it.
- **Low αs.** NNLL C-parameter shoulder resummation still misses Z-pole data ([arXiv:2612.25110](https://arxiv.org/abs/2612.25110)), while updated SCET thrust and heavy-jet-mass fits confirm the low value ([arXiv:2612.24985](https://arxiv.org/abs/2612.24985)).
- **CMB birefringence at 4.8σ.** The radio-galaxy measurement, β = −0.3 ± 1.3° ([arXiv:2612.25071](https://arxiv.org/abs/2612.25071)), cannot discriminate.
- **Belle II K⁺+invisible.** The narrow-resonance reading is strained by a Belle limit 7× below the reference rate ([arXiv:2612.23066](https://arxiv.org/abs/2612.23066)).

## Recurring references

- Ordering: [arXiv:2612.23152](https://arxiv.org/abs/2612.23152), [arXiv:2612.27390](https://arxiv.org/abs/2612.27390), [arXiv:2612.25025](https://arxiv.org/abs/2612.25025)
- LZ: [arXiv:2612.25030](https://arxiv.org/abs/2612.25030), [arXiv:2612.25333](https://arxiv.org/abs/2612.25333), [arXiv:2612.27388](https://arxiv.org/abs/2612.27388), [arXiv:2612.28640](https://arxiv.org/abs/2612.28640)
- HVP/ππ: [arXiv:2612.23117](https://arxiv.org/abs/2612.23117), [arXiv:2612.23140](https://arxiv.org/abs/2612.23140), [arXiv:2612.24786](https://arxiv.org/abs/2612.24786), [arXiv:2612.27148](https://arxiv.org/abs/2612.27148), [arXiv:2612.30784](https://arxiv.org/abs/2612.30784)
- Bound-state QED: [arXiv:2612.29281](https://arxiv.org/abs/2612.29281), [arXiv:2612.26383](https://arxiv.org/abs/2612.26383)
- GPU generation: [arXiv:2612.27381](https://arxiv.org/abs/2612.27381), [arXiv:2612.31171](https://arxiv.org/abs/2612.31171), [arXiv:2612.30880](https://arxiv.org/abs/2612.30880)
- Phase transitions: [arXiv:2612.28300](https://arxiv.org/abs/2612.28300), [arXiv:2612.27343](https://arxiv.org/abs/2612.27343), [arXiv:2612.27476](https://arxiv.org/abs/2612.27476), [arXiv:2612.31337](https://arxiv.org/abs/2612.31337)
- Tomography/interference: [arXiv:2612.29523](https://arxiv.org/abs/2612.29523), [arXiv:2612.27204](https://arxiv.org/abs/2612.27204), [arXiv:2612.28493](https://arxiv.org/abs/2612.28493)
- Dense matter: [arXiv:2612.27161](https://arxiv.org/abs/2612.27161) (with [arXiv:2612.26762](https://arxiv.org/abs/2612.26762), [arXiv:2612.27160](https://arxiv.org/abs/2612.27160))
- Migdal: [arXiv:2612.27371](https://arxiv.org/abs/2612.27371)
- C₉: [arXiv:2612.28213](https://arxiv.org/abs/2612.28213)
- Ultralight fields, a steady minor thread: [arXiv:2612.23131](https://arxiv.org/abs/2612.23131), [arXiv:2612.27354](https://arxiv.org/abs/2612.27354), [arXiv:2612.31329](https://arxiv.org/abs/2612.31329)
