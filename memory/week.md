# The Cross Section — Rolling synthesis, week ending 2026-12-04

The week's main story was a gradual audit of claims. In flavour, BaBar's new semileptonic-tag R(D*) result disagrees with BaBar's other tag, and including it pulls the world picture back toward the SM. On the HVP inclusive side, BESIII was isolated as the outlier. Methods papers kept asking what can actually be determined, whether GPDs from data, entanglement from decay angles, or new physics at Tera-Z. AI tooling settled on one design: agents propose, deterministic code verifies. Unresolved excesses (the ATLAS instanton-like excess, the LZ event, the birefringence β hint) got follow-ups that test them without resolving them.

## Running themes

- **Verifier-gated agents (heating up).** Agent-assisted work appeared on most days, always with a deterministic or independent check:
  - DiaGen offers byte-identical output as the verifiable component ([arXiv:2611.41668](https://arxiv.org/abs/2611.41668)).
  - ADROIT leaves the physics to established codes ([arXiv:2611.38197](https://arxiv.org/abs/2611.38197)).
  - flavorSU hands an LLM planner off to tensor algebra ([arXiv:2612.00923](https://arxiv.org/abs/2612.00923)).
  - FeynFacet results were checked against analytic and crossing calculations ([arXiv:2612.05480](https://arxiv.org/abs/2612.05480)).
  - Usovitsch ([arXiv:2612.01580](https://arxiv.org/abs/2612.01580)) documented which agent errors validation caught in an 11,515-diagram two-loop EW calculation.
  - A related line edits network weights only behind an acceptance test: Maier et al. ([arXiv:2611.41264](https://arxiv.org/abs/2611.41264)), then Bal et al. for generator systematics ([arXiv:2612.00181](https://arxiv.org/abs/2612.00181)).
- **Identifiability and degeneracy audits (heating up).**
  - GPDs: three papers in a week. Yu et al.'s pixel GPDs are never pointwise unique ([arXiv:2611.37868](https://arxiv.org/abs/2611.37868)). Cloët et al. find CFFs fix only ~15% of the u−d variation at LO ([arXiv:2612.00206](https://arxiv.org/abs/2612.00206)). Both follow Čuić (11-26).
  - Model degeneracies: Greljo et al. ([arXiv:2612.04481](https://arxiv.org/abs/2612.04481)), Zhang ([arXiv:2612.05979](https://arxiv.org/abs/2612.05979)) and Hilgenberg et al. ([arXiv:2612.05283](https://arxiv.org/abs/2612.05283)).
  - Jet interpretability: Neeraj et al. ([arXiv:2611.35801](https://arxiv.org/abs/2611.35801)) find ParT uses IRC-safe information without encoding it IRC-safely, the same failure class as Bonnet-Guerrini (11-23).
- **Collider quantum information (steady).**
  - Aguilar-Saavedra et al. ([arXiv:2611.37937](https://arxiv.org/abs/2611.37937)) certify oscillating $B_s$ entanglement without full tomography, projected above 4σ on current LHCb data.
  - Chen et al. ([arXiv:2612.04428](https://arxiv.org/abs/2612.04428)) show spin-summed decay angles miss the antisymmetric density-matrix part, so alignment data alone generally cannot certify entanglement.
  - Rawat et al. ([arXiv:2612.05440](https://arxiv.org/abs/2612.05440)) reread Super-K's day–night asymmetry as flavour entanglement at 3.1σ.
- **Fragile GW phase-transition forecasts (steady).**
  - Tasillo ([arXiv:2611.35099](https://arxiv.org/abs/2611.35099)) finds the PTA phase-transition preference clears 3σ only if binaries take more than ~5 Gyr to harden. The template choice moves $v$ by more than an order of magnitude.
  - The list of scheme and template sensitivities keeps growing: the matching-scale dependence in Kersten et al. ([arXiv:2612.03636](https://arxiv.org/abs/2612.03636)) and the deflagration knee in Mégevand et al. ([arXiv:2611.35408](https://arxiv.org/abs/2611.35408)).
- **Dark-sector bounds diversifying beyond SN1987A (steady).**
  - Three SN1987A bounds came on 12-02 (e.g. Newstead, [arXiv:2612.01000](https://arxiv.org/abs/2612.01000)).
  - NEON's stellar ²³Na axion limit ([arXiv:2612.04846](https://arxiv.org/abs/2612.04846), [arXiv:2612.04861](https://arxiv.org/abs/2612.04861)) does without supernovae entirely.
  - OJ 287 caps vector-cloud masses independent of how the cloud formed ([arXiv:2612.04512](https://arxiv.org/abs/2612.04512)).
  - Dark-photon strategy gains need no new hardware ([arXiv:2611.38175](https://arxiv.org/abs/2611.38175)).

## Turning points

- **R(D*) softens.** Serao et al. ([arXiv:2612.02076](https://arxiv.org/abs/2612.02076)) find BaBar's two tags differ by χ²≈18 on 2 dof. Adding the new tag cuts the preferred left-handed enhancement from 13.6% to 6.4%, and both dispersion models give intervals that include the SM. Future R(D*) significances should be read against this paper.
- **Inclusive R is consistent with pQCD except BESIII.** Boito et al. ([arXiv:2612.02650](https://arxiv.org/abs/2612.02650)) find the combination within 2.4σ of pQCD, with BESIII more than 3σ high. The HVP concern now splits two ways: BaBar's ISR ππ disagreement on the exclusive side, BESIII on the inclusive side.
- **V_ud radiative corrections cross-checked.** Crosas et al. ([arXiv:2612.02397](https://arxiv.org/abs/2612.02397)) confirm Cao et al. (11-26). The Z-independent O(α²) terms touch V_ud only at ~10⁻⁵, so the floor remains nuclear.
- **Heavy-quark $A_{FB}$ reopened.** DELPHI open data gives the first bottom-flux measurement, at 10.6% precision ([arXiv:2611.35115](https://arxiv.org/abs/2611.35115), [arXiv:2611.35105](https://arxiv.org/abs/2611.35105)). It is a feasibility result, already followed by an FCC-ee route ([arXiv:2612.01431](https://arxiv.org/abs/2612.01431)).
- **Search coverage quantified.** Niedziela ([arXiv:2611.38131](https://arxiv.org/abs/2611.38131)) counts 570 uncovered signatures. Soffi's excess catalogue ([arXiv:2611.40953](https://arxiv.org/abs/2611.40953)) lists what was found where the LHC did look. Together they give a concrete answer to "what counts as elsewhere" for look-elsewhere arguments.

## Open questions

- **ATLAS 3.5σ instanton-like excess.** It still has no look-elsewhere treatment. Narrow dark-shower portals fall short of the required rate ([arXiv:2612.01255](https://arxiv.org/abs/2612.01255)). Lu's charm/event-scale test ([arXiv:2612.04028](https://arxiv.org/abs/2612.04028)) disclaims any calibrated sensitivity.
- **LZ 248 keV event.**
  - New readings: 2→3 scattering ([arXiv:2611.35653](https://arxiv.org/abs/2611.35653)), which does not address solar capture, and a boosted-DM 21-cm follow-up ([arXiv:2612.04498](https://arxiv.org/abs/2612.04498)).
  - LZ's nuclear-recoil fluctuations exceed current models ([arXiv:2611.41671](https://arxiv.org/abs/2611.41671)); that abstract does not discuss the event.
- **Toponium + pseudoscalar.** Djouadi et al.'s interference requirement remains untested by Desai et al. ([arXiv:2611.36746](https://arxiv.org/abs/2611.36746)) and by the new NNLO η_t baseline ([arXiv:2612.00159](https://arxiv.org/abs/2612.00159)).
- **CMB birefringence β hint.** ACT DR6 gives β=0.204°±0.058° ([arXiv:2611.37678](https://arxiv.org/abs/2611.37678)). Motie's model ([arXiv:2612.05577](https://arxiv.org/abs/2612.05577)) gives LiteBIRD a clean test.
- **BaBar self-consistency.** There are now two internal splits in a month: ISR ππ and R(D*). Watch for a collaboration response.
- **PTA hardening time.** The ~5 Gyr threshold sits close to Bringmann et al.'s 6.5 Gyr (11-19), so the phase-transition verdict hinges on binary astrophysics.
- **X(2370) and η′.** A third argument against the glueball reading has appeared ([arXiv:2611.40963](https://arxiv.org/abs/2611.40963)). Separately, Klempt et al. find a 12% extra η′ component at 3.2σ from decays alone and 4.0–6.5σ with transition form factors ([arXiv:2612.02392](https://arxiv.org/abs/2612.02392)).

## Recurring references

- [arXiv:2611.41264](https://arxiv.org/abs/2611.41264): Maier et al., acceptance-tested weight edits. Cited 12-01, 12-02, 12-04.
- [arXiv:2611.37937](https://arxiv.org/abs/2611.37937): Aguilar-Saavedra et al., entanglement certification without tomography. Cited 11-30 and 12-04.
- [arXiv:2611.35115](https://arxiv.org/abs/2611.35115) / [arXiv:2611.35105](https://arxiv.org/abs/2611.35105): DELPHI bottom flux and $\sin^2\theta_{\rm eff}$. Cited 11-30 and 12-02.
- [arXiv:2612.02907](https://arxiv.org/abs/2612.02907): Desai et al., FCC-ee $H\to bs$. Cited 12-03 and 12-04.
- [arXiv:2612.02076](https://arxiv.org/abs/2612.02076): Serao et al., R(D*) consistency.
- [arXiv:2612.02650](https://arxiv.org/abs/2612.02650): Boito et al., inclusive R and HVP.
- [arXiv:2611.38131](https://arxiv.org/abs/2611.38131): Niedziela, uncovered-signature census.
- [arXiv:2611.35099](https://arxiv.org/abs/2611.35099): Tasillo, PTA stress test.
- [arXiv:2612.04861](https://arxiv.org/abs/2612.04861): NEON axion–nucleon bound.
