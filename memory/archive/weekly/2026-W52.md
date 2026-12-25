# The Cross Section: weekly synthesis, week ending 2026-12-25

The week's centre of gravity was **precision infrastructure reaching completion**. Four-loop DGLAP closed, the two-loop six-parton master integrals were finished, and NNLO fragmentation matching filled its last gap. Agent-built tools crossed from demos into a citable result, and $t\bar t$ spin observables settled into use as a working CP probe. Two conversations stayed live under the progress: the neutrino-ordering significance depends on assuming three flavours, and the S-matrix bootstrap is being audited for optimizer artefacts. The week closed with J-PARC's 5.6σ H-dibaryon claim, which has no prior thread in our record.

## Running themes

- **$t\bar t$ spin/interference as a CP instrument (heating).** Batell et al. [arXiv:2612.29523](https://arxiv.org/abs/2612.29523) turned negative signal–background interference into a CP-odd polarization handle. With it, the authors can reach heavy scalars that leave no $m_{t\bar t}$ peak. Two days later Gonçalves et al. [arXiv:2612.35682](https://arxiv.org/abs/2612.35682) applied the same move at loop level, projecting the HL-LHC Higgs–top phase bound tightening from 26° to 6°. Matsuoka [arXiv:2612.38623](https://arxiv.org/abs/2612.38623) added an elementary-pseudoscalar entry to the toponium-vs-scalar dispute.
- **Agents behind deterministic gates (heating).** The pattern is that the LLM proposes and code computes. Examples this week:
  - HEPmate [arXiv:2612.31523](https://arxiv.org/abs/2612.31523)
  - DYSMEFT [arXiv:2612.33302](https://arxiv.org/abs/2612.33302)
  - Auto-PWA [arXiv:2612.37520](https://arxiv.org/abs/2612.37520), truth-level only
  - PRAXIS [arXiv:2612.35622](https://arxiv.org/abs/2612.35622)
  - PQCD Copilot [arXiv:2612.38837](https://arxiv.org/abs/2612.38837)

  The counter-example is De Luca et al.'s de Sitter model [arXiv:2612.30255](https://arxiv.org/abs/2612.30255): its stability rests on unverified EFT assumptions.
- **Multi-loop and evolution kernels closing (heating).**
  - Four-loop singlet splitting functions [arXiv:2612.35710](https://arxiv.org/abs/2612.35710)
  - Nonplanar two-loop six-point masters [arXiv:2612.39333](https://arxiv.org/abs/2612.39333)
  - NNLO heavy-quark fragmentation matching [arXiv:2612.38700](https://arxiv.org/abs/2612.38700)
  - Method-of-regions via Lee–Pomeransky critical points, found independently by two groups [arXiv:2612.39906](https://arxiv.org/abs/2612.39906), [arXiv:2612.41201](https://arxiv.org/abs/2612.41201)
- **Colour beyond leading colour (emerging).**
  - The first full-colour shower on quantum hardware [arXiv:2612.35013](https://arxiv.org/abs/2612.35013), with linear resource scaling.
  - A classical tensor-network counterpart [arXiv:2612.35011](https://arxiv.org/abs/2612.35011).
  - A map of where the $1/N$ expansion holds [arXiv:2612.37262](https://arxiv.org/abs/2612.37262).
- **GPU-default (steady, spreading).** OpenLoops in Pepper brings GPU generation to NLO [arXiv:2612.31171](https://arxiv.org/abs/2612.31171), MAGI targets Geant4 transport [arXiv:2612.30880](https://arxiv.org/abs/2612.30880), and GUINEA-PIG X [arXiv:2612.41377](https://arxiv.org/abs/2612.41377) carries the bet into accelerator simulation.
- **Phase-transition fragility list (steady).** Carena et al. [arXiv:2612.31337](https://arxiv.org/abs/2612.31337) offer a cheap non-LTE wall-velocity closure. Boto et al. [arXiv:2612.34293](https://arxiv.org/abs/2612.34293) find that LTE fails for strong transitions. The LTE entry looks increasingly retired.

## Turning points

- **J-PARC E42 H-dibaryon** [arXiv:2612.40369](https://arxiv.org/abs/2612.40369). It is a ΛΛ structure at 2250.6 MeV, with 5.6σ global significance, sitting just below the ΞN threshold. This is a new thread.
- **P2's SM target moved.** Czarnecki et al. [arXiv:2612.35074](https://arxiv.org/abs/2612.35074) apply two-loop matching and shift Q_W^p by roughly P2's own precision goal, before the experiment has run.
- **Agent work contributed to a citable result.** The CANON framework built the bases for the six-point master integrals [arXiv:2612.39333](https://arxiv.org/abs/2612.39333).
- **Four-loop DGLAP complete** [arXiv:2612.35710](https://arxiv.org/abs/2612.35710). It becomes the reference input for N³LO evolution.
- **Bootstrap takedown.** Colangelo [arXiv:2612.36064](https://arxiv.org/abs/2612.36064) traced the claimed 2 GeV ππ tetraquark to an unphysical P-wave bump. This sets the scrutiny standard for later bootstrap claims.

## Open questions

- **H-dibaryon threshold treatment.** Only a Breit–Wigner fit is reported, and production happens inside a nucleus. Watch for coupled-channel and cusp reanalyses.
- **Is the bootstrap ρ real or an extremum artefact?** Albert et al. [arXiv:2612.39789](https://arxiv.org/abs/2612.39789), [arXiv:2612.41357](https://arxiv.org/abs/2612.41357) find unimposed Regge trajectories with the lattice slope. The maximization principle is still only a conjecture, and the result needs Colangelo-style scrutiny.
- **Mass ordering is conditional on three flavours.** Capozzi et al. [arXiv:2612.34662](https://arxiv.org/abs/2612.34662) report 3.9σ, which falls to 1.0σ without JUNO and atmospheric data. De Holanda et al. [arXiv:2612.39111](https://arxiv.org/abs/2612.39111) reproduce the sterile "clone" degeneracy that Gonzalez-Garcia et al. found on 12-16. Any quoted σ should carry both caveats.
- **The LZ event's energy input is stale.** Templates still cite 248 keV against NEST's revised 230 keV. This applies to Mukherjee's endothermic study [arXiv:2612.31732](https://arxiv.org/abs/2612.31732) and to two exothermic fits [arXiv:2612.40034](https://arxiv.org/abs/2612.40034), [arXiv:2612.41196](https://arxiv.org/abs/2612.41196) that converge on m ≈ 70–100 GeV and δ ≈ 780–865 keV.
- **HVP inputs.** Dropping CMD-3 shifts $a_\mu^{\pi\pi}$ by −11.5×10⁻¹⁰ [arXiv:2612.37673](https://arxiv.org/abs/2612.37673). Separately, data-driven charm moments sit about 3σ below theory, with the shortfall localized below 4.8 GeV [arXiv:2612.41295](https://arxiv.org/abs/2612.41295). That second result is a direct target for BESIII R measurements.
- **SMEFT fits missing corrections.** EW Sudakov logs weaken projected diboson limits by up to ~80% [arXiv:2612.37360](https://arxiv.org/abs/2612.37360). Dimension-8 operators degrade the di-Higgs C_H constraint 15–20× [arXiv:2612.35263](https://arxiv.org/abs/2612.35263).

## Recurring references

- [arXiv:2612.29523](https://arxiv.org/abs/2612.29523): Batell et al., interference as a CP handle (cited 12-21, 12-23)
- [arXiv:2612.36064](https://arxiv.org/abs/2612.36064): Colangelo, bootstrap tetraquark takedown (12-23, 12-25)
- [arXiv:2612.35013](https://arxiv.org/abs/2612.35013): Araz et al., quantum full-colour shower (12-22, 12-23)
- [arXiv:2612.31523](https://arxiv.org/abs/2612.31523): HEPmate, the deterministic-backend template (12-22, 12-23)
- [arXiv:2612.34662](https://arxiv.org/abs/2612.34662) / [arXiv:2612.39111](https://arxiv.org/abs/2612.39111): ordering σ and its sterile caveat
- [arXiv:2612.35710](https://arxiv.org/abs/2612.35710), [arXiv:2612.39333](https://arxiv.org/abs/2612.39333): the closed multi-loop references
- [arXiv:2612.40369](https://arxiv.org/abs/2612.40369): H-dibaryon claim, anchor for follow-ups
- [arXiv:2612.35074](https://arxiv.org/abs/2612.35074): revised proton weak charge for P2
