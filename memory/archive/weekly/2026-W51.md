# The Cross Section: rolling synthesis, week ending 2026-12-18

This was a week of numbers being checked. The neutrino mass-ordering preference reached a headline 3.8σ ([arXiv:2612.18488](https://arxiv.org/abs/2612.18488)) and then spent four days being qualified: a sterile-neutrino stress test cut it below 2σ, and NuFit 7.0 showed it depends on collaboration-supplied atmospheric χ² tables. Precision theory closed two long-running puzzles. Bound-state QED explained helium's 9σ ionization-energy gap, and an independent analysis concluded MARVEL saw no Migdal events. LZ's lone event was re-fit to a lower recoil energy, which shifts every interpretation built on it. The audit of inference tooling kept producing concrete fixes. Three groups delivered the first new perturbative order for cold quark matter since 1977.

## Running themes

**Neutrino mass ordering: heating, but now heavily caveated.**
- Beccaria et al. ([arXiv:2612.18488](https://arxiv.org/abs/2612.18488)) quote Δχ² = 14.1 for normal ordering, a nominal 3.8σ. Most of the gain comes from cross-experiment agreement on |Δm²₃₁| under normal ordering, not from JUNO's standalone reach.
- Gonzalez-Garcia et al. ([arXiv:2612.23152](https://arxiv.org/abs/2612.23152)) add a fourth neutrino. Reactors alone then lose the ordering, and normal ordering survives below 2σ only with solar priors.
- NuFit 7.0 ([arXiv:2612.27390](https://arxiv.org/abs/2612.27390)) finds:
  - Δχ² = 2.1 without atmospheric data;
  - 5.0 with its own IceCube analysis;
  - 14.2 only when external IceCube, SK and ORCA χ² tables are added.
- The 3.8σ is therefore conditional on three flavours and on external likelihood tables.
- A parallel thread treats ν–nucleus interaction modelling as the dominant systematic. Dolan ([arXiv:2612.18576](https://arxiv.org/abs/2612.18576)) names it as such, and NUTMEG ([arXiv:2612.24810](https://arxiv.org/abs/2612.24810)) raises DUNE-like 68% coverage from 13% to 72%.

**Auditing the inference plumbing: steady and productive.** Four results this week:
- Argüelles et al. ([arXiv:2612.17778](https://arxiv.org/abs/2612.17778)) show the marginalized L_Eff likelihood biases signal strength by 19%, rising to 2× in extreme cases. Their drop-in replacement is L_MS.
- Kasieczka et al. ([arXiv:2612.17524](https://arxiv.org/abs/2612.17524)) use a scaling-law "kink test" to catch memorization in generative models.
- Zhang et al. ([arXiv:2612.18791](https://arxiv.org/abs/2612.18791)) find Bayesian evidence for Taiji phase-transition signals unstable and switch to profile likelihoods.
- Gambhir et al. ([arXiv:2612.23145](https://arxiv.org/abs/2612.23145)) and Elmer et al. ([arXiv:2612.25304](https://arxiv.org/abs/2612.25304)) offer calibrated alternatives to cut-and-count analyses and to surrogate amplitudes.

The shared direction is moving from self-audit to replacement tools.

**Bound-state QED precision: heating, with a turning point.**
- Liu ([arXiv:2612.26383](https://arxiv.org/abs/2612.26383)) completes the three-loop C₅₀ Lamb-shift coefficient. This removes CODATA's theory uncertainties of 0.34 kHz for H and 11 kHz for He⁺.
- Czarnecki et al. ([arXiv:2612.29281](https://arxiv.org/abs/2612.29281)) close helium's gap (see Turning points).
- Price ([arXiv:2612.27148](https://arxiv.org/abs/2612.27148)) extends YFS resummation to all-order collinear logs. This bears on November's YFS–KKMC radiative-return spread.

**LZ230616 and low-mass dark-matter anomalies: reframed.**
- Newstead et al. ([arXiv:2612.25030](https://arxiv.org/abs/2612.25030)) find LZ's published efficiency curve mis-modelled at the upper edge of the search window. The best-fit recoil moves from 248 to 230 keV.
- For 1 TeV endothermic inelastic DM, the allowed region now reaches δ≈190 keV, which eases the squeeze toward the kinematic wall.
- Kalhor ([arXiv:2612.25333](https://arxiv.org/abs/2612.25333)) shows tungsten/xenon yield ratios near proton–neutron cancellation can swing ~166× with the form-factor model. This weakens CRESST cross-checks of tuned-interference fits.
- New models keep arriving:
  - McKeen et al. ([arXiv:2612.27388](https://arxiv.org/abs/2612.27388)) tie the inelastic splitting to neutrino masses and survive the solar-annihilation constraint.
  - Sheng et al. ([arXiv:2612.28640](https://arxiv.org/abs/2612.28640)) propose ≳100 TeV higgsinos that evade solar capture.

**Axions and ultralight fields: steady.**
- Li et al. ([arXiv:2612.18856](https://arxiv.org/abs/2612.18856)) close the remaining Turner window for pure proton coupling using reactor data (see Turning points).
- Liu et al. ([arXiv:2612.18656](https://arxiv.org/abs/2612.18656)) find ICARUS atmospheric-muon limits more than 10× beyond existing ones above the muon mass.
- On superradiance:
  - Benabou ([arXiv:2612.23131](https://arxiv.org/abs/2612.23131)) turns self-gravity depletion of scalar clouds into a deci-hertz signal.
  - Baryakhtar et al. ([arXiv:2612.27354](https://arxiv.org/abs/2612.27354)) show vector clouds are not depleted, so existing searches already exclude about a decade of mass around 10⁻¹³ eV.

**Phase-transition theory systematics: steady.**
- Wang et al. ([arXiv:2612.28300](https://arxiv.org/abs/2612.28300)) find matched one-loop rates substantially underestimate real-time Langevin decay rates.
- Feng et al. ([arXiv:2612.27343](https://arxiv.org/abs/2612.27343)) show Landau-gauge calculations can flip LVK exclusion verdicts.
- Chen et al. ([arXiv:2612.27476](https://arxiv.org/abs/2612.27476)) show that apparent percolation need not mean completion.

## Turning points

- **Helium 2³S₁ gap closed.** An mα^{15/2} term shifts ⁴He by 0.45(5) MHz against an observed gap of 0.477(53) MHz ([arXiv:2612.29281](https://arxiv.org/abs/2612.29281)). Fifth-force models motivated by that gap lose their basis.
- **MARVEL Migdal claim refuted independently.** At least four of six events are hydrogen recoils, and the molecular loophole left by Cox et al. (12-10) is now closed ([arXiv:2612.27371](https://arxiv.org/abs/2612.27371)).
- **LZ recoil energy revised to 230 keV.** The simulated efficiency and event likelihood are public ([arXiv:2612.25030](https://arxiv.org/abs/2612.25030)), and every prior fit needs redoing.
- **Turner window closed for proton coupling.** Li et al. use ¹¹B* de-excitation lines and Bugey-5 data ([arXiv:2612.18856](https://arxiv.org/abs/2612.18856)). The KSVZ cosmological triangle and nearly all DFSZ benchmarks are excluded without relying on cosmology.
- **Cold quark matter at N³LO.** A coordinated release ([arXiv:2612.26762](https://arxiv.org/abs/2612.26762), [arXiv:2612.27160](https://arxiv.org/abs/2612.27160), [arXiv:2612.27161](https://arxiv.org/abs/2612.27161)) gives the first new order since 1977. Gorda et al. is the version EOS studies will use.

## Open questions

- **Ordering robustness.** Watch for resolution of NuFit's two internal tensions above 3σ: SK reactor data on Δm²₂₁, and ORCA on |Δm²₃ℓ|. Watch also for whether collaborations release their atmospheric likelihoods.
- **LZ refits.** It is unclear whether the McKeen et al. fit uses the revised 230 keV recoil. Expect refits of earlier templates.
- **ππ / HVP.** Chanturia et al. ([arXiv:2612.23117](https://arxiv.org/abs/2612.23117)) find inelastic channels favour CMD-3 and pull KLOE upward. The authors flag that the formalism still needs upgrades.
- **C₉: charm loop or Z′.** Both explanations beat the SM by ~7σ in a joint b→s and b→d fit ([arXiv:2612.28213](https://arxiv.org/abs/2612.28213)). R_K at LHCb Upgrade II would separate them at ~6σ.
- **ATLAS instanton-like 3.5σ excess.** The proposed test is the D⁰→Kπ fraction per thousand signal events: ~23 if charm is always present versus ~3 if it is mass-suppressed ([arXiv:2612.25277](https://arxiv.org/abs/2612.25277)).
- **Low αs.** C-parameter shoulder resummation at NNLL still misses Z-pole data ([arXiv:2612.25110](https://arxiv.org/abs/2612.25110)). Updated thrust and heavy-jet-mass fits confirm the low value ([arXiv:2612.24985](https://arxiv.org/abs/2612.24985)).
- **Smaller threads to watch:**
  - Belle II K⁺+invisible is under strain from a nearby Belle limit ([arXiv:2612.23066](https://arxiv.org/abs/2612.23066)).
  - The 4.8σ CMB birefringence question remains open after radio-galaxy data came out consistent with both zero and the hint ([arXiv:2612.25071](https://arxiv.org/abs/2612.25071)).
  - A varying electron mass lifts the cosmological neutrino mass back above the normal-ordering floor once SH0ES is included ([arXiv:2612.25025](https://arxiv.org/abs/2612.25025)).

## Recurring references

- **Mass ordering:** [arXiv:2612.18488](https://arxiv.org/abs/2612.18488), [arXiv:2612.23152](https://arxiv.org/abs/2612.23152), [arXiv:2612.27390](https://arxiv.org/abs/2612.27390)
- **Inference audit:** [arXiv:2612.17778](https://arxiv.org/abs/2612.17778)
- **LZ:** [arXiv:2612.25030](https://arxiv.org/abs/2612.25030)
- **Migdal:** [arXiv:2612.27371](https://arxiv.org/abs/2612.27371)
- **Helium / QED:** [arXiv:2612.29281](https://arxiv.org/abs/2612.29281), [arXiv:2612.26383](https://arxiv.org/abs/2612.26383)
- **Dense QCD:** [arXiv:2612.27161](https://arxiv.org/abs/2612.27161)
- **Axions:** [arXiv:2612.18856](https://arxiv.org/abs/2612.18856)
- **ν–nucleus modelling:** [arXiv:2612.24810](https://arxiv.org/abs/2612.24810)
