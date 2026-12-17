# The Cross Section: rolling synthesis, week ending 2026-12-17

The week's biggest movements were corrections to headline numbers. The LZ event (LZ230616), which the field has interpreted since September, had its recoil energy revised downward from 248 to 230 keV by a detector-modelling audit. The neutrino mass-ordering preference jumped to a nominal 3.8σ and was shown two days later to depend on three-flavour assumptions. The ~20 GeV Fermi-LAT excess was confirmed as real, but its dark-matter reading was closed. Underneath these, the autumn's audit of inference and uncertainty tooling kept spreading, and e⁺e⁻ precision infrastructure (FCC-ee loops, HVP generators) kept accumulating. The week closed with the first new perturbative order for cold quark matter since 1977.

## Running themes

- **LZ230616 interpretation (heating up).**
  - IRIS [arXiv:2612.16001](https://arxiv.org/abs/2612.16001) had an agent propose models, with deterministic code fitting public LZ data. Its best fit is a 156 GeV Dirac state with a 170 keV splitting, at 2.9σ. Its tests: a 7× June/December modulation and no argon signal. Its abstract does not address solar capture.
  - Stellar slingshots cannot fill the high-velocity tail that halo readings need [arXiv:2612.16708](https://arxiv.org/abs/2612.16708).
  - Newstead et al. [arXiv:2612.25030](https://arxiv.org/abs/2612.25030) then moved the event itself (see Turning points).
  - Tungsten/xenon yield ratios near proton–neutron cancellation swing up to ~166× with the form-factor model [arXiv:2612.25333](https://arxiv.org/abs/2612.25333). This clouds any CRESST cross-check of tuned-interference fits like IRIS's.

- **Mass ordering and its systematics (heating up).**
  - Beccaria et al. [arXiv:2612.18488](https://arxiv.org/abs/2612.18488) reach Δχ² = 14.1 for normal ordering, up from November's 1.9σ. The gain comes mainly from cross-experiment |Δm²₃₁| agreement involving JUNO.
  - Gonzalez-Garcia et al. [arXiv:2612.23152](https://arxiv.org/abs/2612.23152) add a sterile neutrino and get normal ordering below 2σ.
  - ν–nucleus interaction modelling is named the dominant long-baseline systematic [arXiv:2612.18576](https://arxiv.org/abs/2612.18576). NUTMEG [arXiv:2612.24810](https://arxiv.org/abs/2612.24810) attacks it with a differentiable generator that raises 68% coverage from 13% to 72%.
  - On the cosmology side, a varying electron mass plus SH0ES lifts Σm_ν back above the normal-ordering floor [arXiv:2612.25025](https://arxiv.org/abs/2612.25025).

- **Inference and uncertainty self-audit (steady, broadening).** November's audit has reached the likelihoods, generators and calibrations themselves:
  - The widely used L_Eff overestimates signal strength by up to 2×. The drop-in fix L_MS is in [arXiv:2612.17778](https://arxiv.org/abs/2612.17778).
  - q/g template fits miss a 50% quark mixture by 14 points after a generator change [arXiv:2612.16797](https://arxiv.org/abs/2612.16797).
  - Surrogate-amplitude errors don't average out in bins [arXiv:2612.25304](https://arxiv.org/abs/2612.25304).
  - The audit also reached KATRIN refits [arXiv:2612.15661](https://arxiv.org/abs/2612.15661), memorization tests for jet generators [arXiv:2612.17524](https://arxiv.org/abs/2612.17524), and discriminator-weighting [arXiv:2612.23145](https://arxiv.org/abs/2612.23145).
  - Agentic physics is splitting into two camps. IRIS (like CRAFTS) uses a deterministic verifier gate, while Phenomaton [arXiv:2612.24004](https://arxiv.org/abs/2612.24004) relies on inspectable execution records.

- **e⁺e⁻ precision plumbing (steady).**
  - For FCC-ee: two-loop EW counterterms with NNLO EW H→bb̄ [arXiv:2612.16594](https://arxiv.org/abs/2612.16594), which pairs with 12-08's O(αs⁴); four-loop singlet axial form factors [arXiv:2612.16530](https://arxiv.org/abs/2612.16530); and SMEFT e⁺e⁻→γγ for luminosity [arXiv:2612.17149](https://arxiv.org/abs/2612.17149).
  - On the HVP side, the radiative-return generator-spread question gained new entries [arXiv:2612.16612](https://arxiv.org/abs/2612.16612), [arXiv:2612.24786](https://arxiv.org/abs/2612.24786), and YFS collinear-log resummation [arXiv:2612.27148](https://arxiv.org/abs/2612.27148).

## Turning points

- **Fermi ~20 GeV excess: real, but not dark matter.** Foster et al. [arXiv:2612.15648](https://arxiv.org/abs/2612.15648) find a morphology that tracks the Fermi bubbles, not an annihilation profile. Noether [arXiv:2612.15760](https://arxiv.org/abs/2612.15760) excludes resonant annihilation in 43 of 45 analytic-halo fits. Only baryon-free halos escape. This thread should fade unless a cored-halo argument returns.
- **LZ event moved to 230 keV.** [arXiv:2612.25030](https://arxiv.org/abs/2612.25030) puts the 68% range at 216–258 keV. Every recoil-energy-based fit since September inherits the shift. The 1 TeV endothermic inelastic region now reaches δ≈190 keV, easing the kinematic-wall squeeze.
- **Turner window closed from the lab.** ¹¹B* lines plus Bugey-5 data close the window above SNO for pure proton coupling. The same work excludes the KSVZ cosmological triangle and most DFSZ benchmarks [arXiv:2612.18856](https://arxiv.org/abs/2612.18856).
- **N³LO cold quark-matter pressure.** A coordinated three-paper release [arXiv:2612.26762](https://arxiv.org/abs/2612.26762), [arXiv:2612.27160](https://arxiv.org/abs/2612.27160), [arXiv:2612.27161](https://arxiv.org/abs/2612.27161) delivers this result. The Gorda et al. paper is the version with an error estimate and is the one equation-of-state studies will use.

## Open questions

- **Which ordering number to quote.** It is 3.8σ (three flavours) versus below 2σ (3+1). Watch for responses to the sterile stress test and for θ₂₃ octant movement, currently ~1σ second octant.
- **LZ230616.**
  - Do IRIS and the other fits survive refitting with the public NEST efficiency?
  - Does solar capture get applied to the agent-built model?
  - Watch for modulation or argon tests.
- **ππ / HVP tension.** Chanturia et al. [arXiv:2612.23117](https://arxiv.org/abs/2612.23117), with formalism in [arXiv:2612.23140](https://arxiv.org/abs/2612.23140), find inelastic channels favour CMD-3 and pull KLOE up. The authors flag needed formalism upgrades. November's BaBar self-disagreement (~8×10⁻¹⁰) remains the backdrop.
- **Low αs from event shapes.** NNLL C-parameter shoulder resummation still misses Z-pole data [arXiv:2612.25110](https://arxiv.org/abs/2612.25110). Updated SCET fits confirm the low value [arXiv:2612.24985](https://arxiv.org/abs/2612.24985).
- **Smaller watch-list items.**
  - The ATLAS 3.5σ instanton-like excess now has a measurable charm-fraction discriminator (~23 vs ~3 D⁰→Kπ per thousand signal events) [arXiv:2612.25277](https://arxiv.org/abs/2612.25277).
  - Cosmic birefringence (4.8σ CMB hint) remains unresolved by radio galaxies [arXiv:2612.25071](https://arxiv.org/abs/2612.25071).
  - The Belle II K⁺+invisible narrow-resonance reading is under strain [arXiv:2612.23066](https://arxiv.org/abs/2612.23066).

## Recurring references

- [arXiv:2612.18488](https://arxiv.org/abs/2612.18488): the 3.8σ global ordering fit. Pair it with [arXiv:2612.23152](https://arxiv.org/abs/2612.23152).
- [arXiv:2612.25030](https://arxiv.org/abs/2612.25030): the LZ efficiency correction, with a public event likelihood.
- [arXiv:2612.16001](https://arxiv.org/abs/2612.16001): IRIS, the agent-built LZ model, cited again on 12-17.
- [arXiv:2612.15648](https://arxiv.org/abs/2612.15648): the morphology test behind the closure of the 20 GeV excess's DM reading.
- [arXiv:2612.17778](https://arxiv.org/abs/2612.17778): the L_Eff bias and its L_MS fix.
- [arXiv:2612.23117](https://arxiv.org/abs/2612.23117): the unitarity-based argument on the ππ datasets.
- [arXiv:2612.27161](https://arxiv.org/abs/2612.27161): the complete N³LO cold quark-matter pressure.
- [arXiv:2612.16594](https://arxiv.org/abs/2612.16594): the reference two-loop EW counterterms for FCC-ee.
