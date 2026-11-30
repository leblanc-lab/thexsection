# The Cross Section: rolling synthesis, week ending 2026-11-30

The week's strongest thread was **verification**: proving that an output is right, not just that it was produced. It showed up in three ways. AI agents were scored against sealed injection tests rather than code inspection. Dark-matter and PTA results were stress-tested against assumptions usually left implicit. The look-elsewhere effect got a reference review just as the list of unclosed excesses grows. Model-building for the LZ 248 keV event continued, while the solar-capture bound still goes mostly unaddressed. Precision-theory and parton-extraction work kept arriving, and open data got two sharp demonstrations: one on CMS, one reviving DELPHI's archive.

## Running themes

- **Agents graded by verifiable output (heating up).** HEP-Ex-Bench [arXiv:2611.28194](https://arxiv.org/abs/2611.28194) runs agent-built workflows on sealed CMS open data with injected signals. Gemini 4 Argon scored 60% of the expert reference, GPT 6 Astra 38% and Claude Opus 5.5 31%. The rankings will date; the injection design is the lasting part. CANON [arXiv:2611.33100](https://arxiv.org/abs/2611.33100) repeats the agent-plus-deterministic-verifier pattern from Petit Rosas (11-23) for canonical bases. Devoto et al. [arXiv:2611.33279](https://arxiv.org/abs/2611.33279) (NNLO subtraction code) and NuSrcAgent [arXiv:2611.33324](https://arxiv.org/abs/2611.33324) (IceCube reproduction) extend the pattern. The working standard is Alimena's evidence-over-code criterion (11-19).
- **Auditing quiet assumptions (heating up).**
  - **Halo anisotropy** [arXiv:2611.29197](https://arxiv.org/abs/2611.29197) moves LZ limits by up to 10× below 15 GeV.
  - **Resonant freeze-out without kinetic equilibrium** [arXiv:2611.28230](https://arxiv.org/abs/2611.28230) shifts relic couplings by up to 10×.
  - **PTA fit stress test.** Tasillo's 20-variation test [arXiv:2611.35099](https://arxiv.org/abs/2611.35099) finds the GW template choice dominates the inferred scale.
  - **Look-elsewhere review.** Grosso et al. [arXiv:2611.34888](https://arxiv.org/abs/2611.34888) leave two points unsettled: what counts as "elsewhere," and post-selection bias in ML searches.
- **LZ 248 keV model proliferation (steady, unresolved).** New this week: a deflected-AMSB higgsino [arXiv:2611.33787](https://arxiv.org/abs/2611.33787), which names solar capture as a test; dimension-five endothermic leptophilic scattering [arXiv:2611.34438](https://arxiv.org/abs/2611.34438); and 2→3 scattering [arXiv:2611.35653](https://arxiv.org/abs/2611.35653). The last two never mention solar capture.
- **Partons from Hamiltonians and ill-posed inversions (heating up).** Three Minkowski-space tensor-network PDF papers appeared in two days: [arXiv:2611.31749](https://arxiv.org/abs/2611.31749), [arXiv:2611.31745](https://arxiv.org/abs/2611.31745) and [arXiv:2611.33280](https://arxiv.org/abs/2611.33280). On GPDs, finite elements make the shadow-GPD problem ill-conditioned rather than non-invertible [arXiv:2611.34631](https://arxiv.org/abs/2611.34631). The pixel-GPD Bayesian approach [arXiv:2611.37868](https://arxiv.org/abs/2611.37868) confirms there is no pointwise uniqueness.
- **Jet observables: IRC safety under pressure (steady).** Particle Transformer uses IRC-safe information but does not encode it in an IRC-safe way [arXiv:2611.35801](https://arxiv.org/abs/2611.35801), echoing Bonnet-Guerrini (11-23). Time-weighted energy correlators are IR unsafe at two loops [arXiv:2611.34886](https://arxiv.org/abs/2611.34886). Positivity bounds now constrain multi-point EECs [arXiv:2611.31587](https://arxiv.org/abs/2611.31587).
- **Precision loop technology (steady).** Calabi–Yau and elliptic kernels cover all non-polylogarithmic constants of the planar four-loop electron $g-2$ [arXiv:2611.32854](https://arxiv.org/abs/2611.32854). IBP-free canonical differential equations come from intersection numbers [arXiv:2611.32544](https://arxiv.org/abs/2611.32544).

## Turning points

- **First injection-tested analysis benchmark** [arXiv:2611.28194](https://arxiv.org/abs/2611.28194). Agent analysis claims now have a falsifiable yardstick.
- **The $V_{ud}$ floor is nuclear, not QED.** Two-loop β-decay QED cuts the neutron $\delta_R$ uncertainty about 70× [arXiv:2611.34804](https://arxiv.org/abs/2611.34804). The limit remains Novario's ~6×10⁻⁴ contact term (11-17).
- **The PTA phase-transition verdict hinges on binary hardening.** The preference clears 3σ only if hardening takes more than ~5 Gyr [arXiv:2611.35099](https://arxiv.org/abs/2611.35099), consistent with Bringmann's 6.5 Gyr (11-19).
- **Signature-agnostic L1 selection fits the latency budget.** Examples: a 147 ns learned encoder [arXiv:2611.28355](https://arxiv.org/abs/2611.28355) and a 42.8 ns symbolic anomaly detector [arXiv:2611.30896](https://arxiv.org/abs/2611.30896). The AXOL1TL and GELATO anomaly triggers are already running in Run 3 [arXiv:2611.31311](https://arxiv.org/abs/2611.31311).
- **LEP archive reopened.** DELPHI's bottom flux [arXiv:2611.35115](https://arxiv.org/abs/2611.35115) and the companion $\sin^2\theta_{\rm eff}$ Letter [arXiv:2611.35105](https://arxiv.org/abs/2611.35105) introduce a jet-free observable on an EDM4hep pipeline. This is a feasibility study at 10.6% relative precision.

## Open questions

- **LZ event vs. solar capture.** Will any new model confront the bound that has excluded the higgsino reading since Pospelov? Anisotropic halos give kinematic access for higgsino splittings, but the authors stress this does not establish viability [arXiv:2611.29197](https://arxiv.org/abs/2611.29197).
- **Unclosed excesses and look-elsewhere.** The ATLAS 3.5σ instanton-like excess has no look-elsewhere treatment. Keshet's triads (2.8σ blind, 6.1σ combined) are unresolved. Watch for whether practice changes after [arXiv:2611.34888](https://arxiv.org/abs/2611.34888).
- **Mass ordering.** T2K's Gd-loaded update [arXiv:2611.32106](https://arxiv.org/abs/2611.32106) favours normal ordering but quotes no significances. It bears on the 1.9σ global hint (Machado, 11-11).
- **Toponium.** Djouadi's complex-$\kappa$ interference [arXiv:2611.09666](https://arxiv.org/abs/2611.09666) extends Monday's toponium paper [arXiv:2611.27704](https://arxiv.org/abs/2611.27704). The $t\bar t$-threshold reanalysis [arXiv:2611.36746](https://arxiv.org/abs/2611.36746) includes no pseudoscalar, so the interference requirement is still untested.
- **Heavy-quark $A_{FB}$ tension.** It is not settled by the DELPHI result, so watch for a calibrated tagger or SLC follow-up.
- **Agent verdicts still missing.** Devoto et al. [arXiv:2611.33279](https://arxiv.org/abs/2611.33279) give no comparison outcome.
- **Smaller hints to track.**
  - CMS's 146 GeV $e\mu$ excess, with an FCC-ee probe in [arXiv:2611.31388](https://arxiv.org/abs/2611.31388).
  - ACT DR6 birefringence, β = 0.204°±0.058° [arXiv:2611.37678](https://arxiv.org/abs/2611.37678).
  - $R(J/\psi)$ falling between lattice and LHCb [arXiv:2611.34263](https://arxiv.org/abs/2611.34263).

## Recurring references

- [arXiv:2611.28194](https://arxiv.org/abs/2611.28194): HEP-Ex-Bench. It reappeared in the 11-25 listing and anchors the agents thread.
- [arXiv:2611.27704](https://arxiv.org/abs/2611.27704): the toponium $\kappa$ formalism. It reappeared in the 11-25 listing and was extended by [arXiv:2611.09666](https://arxiv.org/abs/2611.09666).
- [arXiv:2611.29197](https://arxiv.org/abs/2611.29197): halo anisotropy, the LZ-limit and higgsino-access anchor.
- [arXiv:2611.34888](https://arxiv.org/abs/2611.34888): the look-elsewhere reference for future significance debates.
- [arXiv:2611.35099](https://arxiv.org/abs/2611.35099): the PTA stress-test template.
- [arXiv:2611.34631](https://arxiv.org/abs/2611.34631) and [arXiv:2611.37868](https://arxiv.org/abs/2611.37868): the paired limits on GPD extraction.
- [arXiv:2611.35801](https://arxiv.org/abs/2611.35801): the interpretability standard (null controls) and the IRC-encoding result.
- [arXiv:2611.34804](https://arxiv.org/abs/2611.34804): the $V_{ud}$ radiative-correction benchmark.
- [arXiv:2611.32854](https://arxiv.org/abs/2611.32854): the four-loop $g-2$ geometric input.
