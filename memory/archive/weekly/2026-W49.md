# The Cross Section: rolling synthesis, week ending 2026-12-03

The week's center of gravity was **consistency checks on established tensions**. R(D*) lost half its preferred new-physics enhancement once BaBar's two tags were found to disagree. The inclusive-R review isolated BESIII as the HVP outlier, while BaBar's ISR ππ split still stands on the exclusive side. Two methodological threads kept strengthening:

- **LLM agents gated by deterministic, verifiable tools.** This design is now built into tools and appears in a frontier two-loop calculation.
- **Identifiability and fragility audits.** These covered GPDs and GW phase-transition forecasts, and both found hard limits on what fits can determine.

Excess bookkeeping also gained infrastructure: a map of unsearched LHC signatures and a public catalogue of reported excesses.

## Running themes

- **HVP inputs (heating up).** Boito et al. [arXiv:2612.02650](https://arxiv.org/abs/2612.02650) find the published $R_{uds}$ data mutually compatible and in agreement with pQCD within 2.4σ, with BESIII more than 3σ high. This complements the exclusive-channel problem, where BaBar's two ISR ππ analyses differ by ~8×10⁻¹⁰.
  - Dong et al. [arXiv:2612.03725](https://arxiv.org/abs/2612.03725) publish tables of a self-consistent Born R and vacuum-polarization factor.
  - Chen et al. [arXiv:2612.04216](https://arxiv.org/abs/2612.04216) give the first NNLO doubly-virtual π⁰ TFF, which will feed the next HLbL update.
- **LFU and flavor (cooling on R(D*)).** Serao et al. [arXiv:2612.02076](https://arxiv.org/abs/2612.02076) is detailed under Turning points.
  - The $B_c$ NNLO pair: Shi [arXiv:2611.40172](https://arxiv.org/abs/2611.40172) follows Tao et al. (11-26).
  - Radiative decays stay SM-like: [arXiv:2611.40150](https://arxiv.org/abs/2611.40150).
  - Capolupo et al. [arXiv:2611.39980](https://arxiv.org/abs/2611.39980) exclude the sign-reversed $S_3$ solution for $C_9$.
- **Agents behind deterministic gates (heating up).** The verifier-gated design (CANON, Petit Rosas) recurred all week:
  - DiaGen's byte-identical output, [arXiv:2611.41668](https://arxiv.org/abs/2611.41668).
  - ADROIT, [arXiv:2611.38197](https://arxiv.org/abs/2611.38197).
  - flavorSU, [arXiv:2612.00923](https://arxiv.org/abs/2612.00923).
  - Usovitsch's agent-built two-loop EW hard function with a documented error log, [arXiv:2612.01580](https://arxiv.org/abs/2612.01580).
  - A sibling line edits network weights after training: Maier et al. [arXiv:2611.41264](https://arxiv.org/abs/2611.41264) add an acceptance test with known truth, and Bal et al. [arXiv:2612.00181](https://arxiv.org/abs/2612.00181) extend this to generator systematics.
- **GW phase-transition fragility (steady).**
  - Tasillo [arXiv:2611.35099](https://arxiv.org/abs/2611.35099) finds the PTA phase-transition preference clears 3σ only if binaries take more than ~5 Gyr to harden. This is close to Bringmann et al.'s 6.5 Gyr from 11-19.
  - Template choice moves the inferred scale by more than 10×.
  - Kersten et al. [arXiv:2612.03636](https://arxiv.org/abs/2612.03636) add matching-scale dependence to the list of fragilities.
  - Kuß et al. [arXiv:2612.02636](https://arxiv.org/abs/2612.02636) find little of the viable region within GW reach.
- **GPD identifiability (heating up).** Three papers in a week say CFFs underdetermine GPDs: Čuić (11-26), Yu et al. [arXiv:2611.37868](https://arxiv.org/abs/2611.37868), and Cloët et al. [arXiv:2612.00206](https://arxiv.org/abs/2612.00206). At LO, CFFs fix only ~15% of the u−d variation.
- **Excess bookkeeping and look-elsewhere (heating up).** Niedziela [arXiv:2611.38131](https://arxiv.org/abs/2611.38131) finds 570 unsearched signatures. Soffi [arXiv:2611.40953](https://arxiv.org/abs/2611.40953) provides the excess catalogue. Together they answer the "what is elsewhere" question left by Grosso et al.'s look-elsewhere review.

## Turning points

- **R(D*) loses ground.** Serao et al. [arXiv:2612.02076](https://arxiv.org/abs/2612.02076) show BaBar's two tags disagree at χ²≈18 on 2 dof. Adding the new tag cuts the preferred left-handed rate enhancement from 13.6% to 6.4%, and both dispersion models give intervals that include the SM. This is BaBar's second internal disagreement in a month.
- **BESIII isolated as the inclusive-R outlier.** This comes from Boito et al. [arXiv:2612.02650](https://arxiv.org/abs/2612.02650).
- **Archive physics reopened.** Ko et al. measure the bottom flux in [arXiv:2611.35115](https://arxiv.org/abs/2611.35115) and extract $\sin^2\theta_{\rm eff}$ from it in [arXiv:2611.35105](https://arxiv.org/abs/2611.35105). Their DELPHI 1994 data runs through an EDM4hep pipeline, and the observable needs no jet or quark-axis reconstruction.
  - This is a feasibility result at 10.6% precision.
  - Liao et al. [arXiv:2612.01431](https://arxiv.org/abs/2612.01431) followed with an FCC-ee route to the same question.
- **Interpretability gets null controls.** Neeraj et al. [arXiv:2611.35801](https://arxiv.org/abs/2611.35801) find ParT uses IRC-safe information but encodes it non-IRC-safely. This is the same failure class Bonnet-Guerrini found on 11-23.
- **A published two-loop discrepancy explained.** Usovitsch traces the mismatch with the published fermionic result to a γ₅ reading point that breaks the photon Ward identity.

## Open questions

- **BaBar's self-consistency.** Both the ISR ππ split and the R(D*) tag split are unresolved.
- **BESIII inclusive R.** BESIII sits more than 3σ above pQCD. Watch for an experimental response.
- **ATLAS 3.5σ instanton-like excess.** It still has no look-elsewhere treatment. The dark-shower reading is strained: Capolupo et al. [arXiv:2612.01255](https://arxiv.org/abs/2612.01255) find narrow portals fall short and a broad scalar breaks the track window. Lu [arXiv:2612.04028](https://arxiv.org/abs/2612.04028) offers an uncalibrated charm/scale test.
- **Toponium.** Huss et al. [arXiv:2612.00159](https://arxiv.org/abs/2612.00159) firm up the NNLO η_t baseline. However, neither it nor Desai et al. [arXiv:2611.36746](https://arxiv.org/abs/2611.36746) addresses the pseudoscalar interference that Djouadi et al. require.
- **LZ 248 keV event.**
  - Fang et al. [arXiv:2611.35653](https://arxiv.org/abs/2611.35653) fit it without addressing solar capture.
  - LZ's calibration [arXiv:2611.41671](https://arxiv.org/abs/2611.41671) shows nuclear-recoil fluctuations exceed current models but is silent on the event.
- **PTA source.** Whether binaries harden in more than ~5 Gyr is the deciding question.
- **Heavy-quark $A_{FB}$ tension.** It was reopened this week but not resolved.
- **Smaller hints to track:**
  - X(2370): the glueball reading faces its third recent challenge in [arXiv:2611.40963](https://arxiv.org/abs/2611.40963).
  - η′: a 12% extra component, per [arXiv:2612.02392](https://arxiv.org/abs/2612.02392).
  - CMB birefringence: ACT DR6 finds β≈0.2°, per [arXiv:2611.37678](https://arxiv.org/abs/2611.37678).
  - Bound dineutron: an extraordinary claim in [arXiv:2612.01361](https://arxiv.org/abs/2612.01361).

## Recurring references

Papers marked † recurred across digests this week. The rest are anchors for follow-ups.

- † [arXiv:2611.35115](https://arxiv.org/abs/2611.35115) / [arXiv:2611.35105](https://arxiv.org/abs/2611.35105): DELPHI bottom flux and $\sin^2\theta_{\rm eff}$.
- † [arXiv:2611.41264](https://arxiv.org/abs/2611.41264): Maier, weight edits with an acceptance test.
- † [arXiv:2611.41668](https://arxiv.org/abs/2611.41668): DiaGen, the deterministic gate.
- [arXiv:2612.02076](https://arxiv.org/abs/2612.02076): R(D*) consistency.
- [arXiv:2612.02650](https://arxiv.org/abs/2612.02650): inclusive R vs pQCD.
- [arXiv:2612.01580](https://arxiv.org/abs/2612.01580): agent-built two-loop EW and the γ₅ discrepancy.
- [arXiv:2611.35099](https://arxiv.org/abs/2611.35099): PTA phase-transition stress test.
- [arXiv:2611.38131](https://arxiv.org/abs/2611.38131), [arXiv:2611.40953](https://arxiv.org/abs/2611.40953): coverage map and excess catalogue.
- [arXiv:2611.35801](https://arxiv.org/abs/2611.35801): ParT interpretability with null controls.
- [arXiv:2612.00206](https://arxiv.org/abs/2612.00206): GPD shadow ambiguity quantified.
- [arXiv:2612.01255](https://arxiv.org/abs/2612.01255): instanton-like excess vs dark showers.
