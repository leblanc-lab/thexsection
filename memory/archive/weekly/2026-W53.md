# The Cross Section — Rolling Synthesis, week ending 2027-01-01

The year closed on infrastructure rather than discovery. The strongest thread was loop technology working past the master-integral bottleneck, which ran all three days and reached four loops. Alongside it:

- **Flavor:** the surviving R(D*) tension got fit and angular tooling, and then a firmer SM anchor for the baryonic channel (Meinel's R(Λc), consistent with LHCb).
- **Resonance poles:** the Λ(1405) singlet/octet question sharpened into a concrete lattice request.
- **Uncertainty audit:** November's self-audit of error bars continued in small pieces, now including top Monte Carlo.
- **Agents:** agent-driven work kept landing on the verifiable side of November's line.
- **Top threshold:** a public off-shell toponium generator arrived, but no refit of the $t\bar t$ threshold excess yet.

## Running themes

**1. Past the master-integral bottleneck (heating).**
- Xu [arXiv:2612.45428](https://arxiv.org/abs/2612.45428) does local subtraction in Schwinger-parameter space with no master integrals. A two-loop triple-Higgs piece with exact masses ran in 57 minutes on a laptop.
- Henn's UNICA [arXiv:2612.49138](https://arxiv.org/abs/2612.49138) fixes boundary constants without a canonical basis. It handled 245 nonplanar three-loop diboson integrals and usually runs faster than AMFlow.
- Tang et al. [arXiv:2612.48359](https://arxiv.org/abs/2612.48359) write canonical equations only for the Laurent coefficients an amplitude needs.
- Chen [arXiv:2612.50322](https://arxiv.org/abs/2612.50322) gives 493 planar four-loop four-point integrals, all but four expressed in HPLs.
- Bell et al. [arXiv:2612.49204](https://arxiv.org/abs/2612.49204) close the last one-loop soft current for two massive emitters.

**2. Uncertainty self-audit, extended to top MC (steady, incremental).**
- Frederix [arXiv:2612.45465](https://arxiv.org/abs/2612.45465) argues NLO-plus-decay $t\bar tW$ bands are too small. The two-b-jet band grows from ±8% to ±11–12%.
- Frixione et al. [arXiv:2612.46139](https://arxiv.org/abs/2612.46139) push negative weights below 1%.
- Jumawan et al. [arXiv:2612.46868](https://arxiv.org/abs/2612.46868) get a false discovery in ATLAS Open Data from a background method that closed in its control region.
- Fujisue [arXiv:2612.50066](https://arxiv.org/abs/2612.50066) builds likelihoods for correlated MC events.
- Rahmat et al. [arXiv:2612.49300](https://arxiv.org/abs/2612.49300) find a 25.8% systematic on an open-data top tagger, led by generator modelling.

**3. Tree-level LFU: tools, then an anchor (warming).**
- R(D*) got no new data this week, only machinery:
  - a B_s→D_s^(*)τν fit that excludes the tensor operator (Huang et al. [arXiv:2612.48088](https://arxiv.org/abs/2612.48088));
  - a B→D₁ angular analysis with 11 CP-odd null tests (Das et al. [arXiv:2612.48819](https://arxiv.org/abs/2612.48819));
  - an LHCb program review (Hicheur [arXiv:2612.47298](https://arxiv.org/abs/2612.47298)).
- Then Meinel [arXiv:2612.50954](https://arxiv.org/abs/2612.50954) gave the baryonic channel its SM anchor.

**4. Resonance poles under scrutiny (steady).**
- Last week's caution applies here: Colangelo on 12-23 traced a bootstrap tetraquark to the optimizer.
- Ji et al. [arXiv:2612.47073](https://arxiv.org/abs/2612.47073) show that chiral extrapolation of the Λ(1405) poles is path-dependent.
- Kim et al. [arXiv:2612.47609](https://arxiv.org/abs/2612.47609) show current lattice data can't resolve the resulting ambiguity.
- Correia et al. [arXiv:2612.45479](https://arxiv.org/abs/2612.45479) make Froissart–Martin a finite-energy bound. The bound is rigorous, but the extremal amplitude's features need checking.
- Lyu et al. [arXiv:2612.46026](https://arxiv.org/abs/2612.46026) find a $J/\psi J/\psi$ quasivirtual pole pair with HAL QCD.
- Guerrieri's TASI lectures [arXiv:2612.51087](https://arxiv.org/abs/2612.51087) include public ππ bootstrap code.

**5. Agents: verifiable or honest about failure (steady).**
- Jha et al. [arXiv:2609.34069](https://arxiv.org/abs/2609.34069) record failed candidates as certificates and check output with Lean. Pass rate rose from 55% to 90%, and the checks caught spurious random-number draws.
- MLCollider [arXiv:2612.46391](https://arxiv.org/abs/2612.46391) fits the "LLM proposes, code computes" pattern and reproduces a human BDT's cuts.
- Cleeve et al. [arXiv:2612.45466](https://arxiv.org/abs/2612.45466) openly report that their space-charge model fails on MicroBooNE data.

*Minor, warming:* the "quantum magic" line moved beyond EW scattering:
- to PMNS unitarity triangles (Ayber et al. [arXiv:2612.47943](https://arxiv.org/abs/2612.47943));
- to de Sitter wavefunctions (Chu et al. [arXiv:2612.49184](https://arxiv.org/abs/2612.49184)).

Ian Low et al. [arXiv:2612.49187](https://arxiv.org/abs/2612.49187) add a caveat: soft-photon decoherence is not collinear-safe.

## Turning points

- **R(Λc) SM anchor.** Meinel [arXiv:2612.50954](https://arxiv.org/abs/2612.50954) gives R(Λc) = 0.3131 ± 0.0085, consistent with LHCb. He also extracts |V_ub/V_cb| = 0.0905 ± 0.0045, which bears on the inclusive/exclusive split. LFU fits should adopt this number.
- **Λ(1405) labels undetermined.** Kim et al. build two interactions that both fit 14 D200 levels with χ² = 16.11 but assign the broader pole to a singlet in one case and an octet in the other. The singlet question is now a specific lattice request rather than a fitting choice.
- **Toponium generator public.** Buonocore et al. [arXiv:2612.46392](https://arxiv.org/abs/2612.46392) implement an off-shell Coulomb Green's function at LO and NLO in POWHEG (hvq and bb̄4l). This is the event-generation layer under the $t\bar t$ threshold excess, which CMS confirmed in a second channel and November recast as an interference fit.
- **Verified agent beats experts.** Jha et al.'s Lean-checked Geant4 CUDA kernel beats Celeritas by 14.9%.

## Open questions

- **$t\bar t$ threshold excess refit.** Buonocore et al. promise an impact study but give no numbers. Watch for a refit using this generator.
- **Λ(1405) ensemble.** Kim et al. propose (m_π, m_K) = (270, 515) MeV at L = 6 fm, where the two predictions differ by 2.6–2.7 MeV. Their resonance is also about 3× wider than BaSc's, which is unresolved.
- **Xenon recoil spectra.** Two spectral shapes now compete for LZ:
  - *Anapole* (Gamboa et al. [arXiv:2612.48187](https://arxiv.org/abs/2612.48187)): a dip near 92 keV and about 16 events at 15–200 keV per event at 200–270 keV. This is the low-recoil test November's fit left open.
  - *Muon-portal Majorana* (Huang et al. [arXiv:2612.50169](https://arxiv.org/abs/2612.50169)): recoils mainly at 100–300 keV. It still quotes 248 keV rather than NEST's 230, and the abstract reports no solar-capture check.
- **O–O jet quenching.** A Pb–Pb-calibrated JETSCAPE model under-suppresses relative to CMS ([arXiv:2612.47939](https://arxiv.org/abs/2612.47939)). Adding hadronic-phase energy loss reproduces the O+O charged-hadron data ([arXiv:2612.49841](https://arxiv.org/abs/2612.49841)). Watch whether the fix holds.
- **αs cross-checks.**
  - Wang's N⁴LL multiplicity result [arXiv:2612.50861](https://arxiv.org/abs/2612.50861) claims agreement with αs(m_Z) = 0.118, but its N⁴LL term is the largest correction beyond NLL. Check convergence before quoting it.
  - Wu et al. [arXiv:2612.48507](https://arxiv.org/abs/2612.48507) get 0.1176 ± 0.0010 from τ decays.
- **Form-factor comparison pending.** Chen et al.'s three-loop γγ*→π hard function [arXiv:2612.48692](https://arxiv.org/abs/2612.48692) should be compared with Feng et al.'s 12-24 N³LO result.
- **Frederix's enlarged b-jet bands.** It is not yet known whether experiments will adopt them.

## Recurring references

- [arXiv:2612.50954](https://arxiv.org/abs/2612.50954): SM R(Λc) and |V_ub/V_cb| (Meinel)
- [arXiv:2612.47073](https://arxiv.org/abs/2612.47073) / [arXiv:2612.47609](https://arxiv.org/abs/2612.47609): Λ(1405) path-dependence and lattice ambiguity pair
- [arXiv:2612.46392](https://arxiv.org/abs/2612.46392): off-shell toponium POWHEG generators
- [arXiv:2612.45465](https://arxiv.org/abs/2612.45465): underestimated b-jet NLO top uncertainties
- [arXiv:2612.49138](https://arxiv.org/abs/2612.49138), [arXiv:2612.45428](https://arxiv.org/abs/2612.45428), [arXiv:2612.50322](https://arxiv.org/abs/2612.50322): the integral-technology trio
- [arXiv:2609.34069](https://arxiv.org/abs/2609.34069): verified-agent benchmark
- [arXiv:2612.48187](https://arxiv.org/abs/2612.48187): anapole low-recoil test for LZ
