# The Cross Section: rolling synthesis, week ending 2026-12-02

This week (11-26 to 12-02) was mostly about **how much a significance is worth**. A look-elsewhere review, a map of LHC search coverage and a catalogue of reported excesses landed within days of each other, and a reanalysis showed that much of the R(D*) tension comes from BaBar's two tags disagreeing with each other. Two other threads advanced:

- **LLM agents** settled on one design: the agent plans or writes code, and a deterministic tool or known-truth test accepts or rejects the result.
- **Second calculations** arrived for β-decay QED and for GPD identifiability.

Dark-matter model-building around LZ continued, but it is still not engaging the solar-capture bound.

## Running themes

**Significance accounting (heating).**
- Grosso et al. ([arXiv:2611.34888](https://arxiv.org/abs/2611.34888)) left two questions open: what counts as "elsewhere," and how to correct the post-selection bias in ML-based searches.
- Niedziela ([arXiv:2611.38131](https://arxiv.org/abs/2611.38131)) supplied a programme-level denominator. Of 990 two-, three- and four-object signatures, 570 have never been searched, and 69 of those appear in simplified BSM models.
- Soffi ([arXiv:2611.40953](https://arxiv.org/abs/2611.40953)) catalogued reported excesses alongside the searches that cover the same signatures.
- Serao et al. ([arXiv:2612.02076](https://arxiv.org/abs/2612.02076)) separated "tension with the SM" from "consistency between measurements."
- A null XRISM line search ([arXiv:2612.00367](https://arxiv.org/abs/2612.00367)) shipped with a simulated look-elsewhere correction. That is the reporting practice the review recommends.

**Agents behind deterministic gates (heating).**
- DiaGen ([arXiv:2611.41668](https://arxiv.org/abs/2611.41668)) offers byte-identical output as the verifiable step in agent workflows.
- flavorSU ([arXiv:2612.00923](https://arxiv.org/abs/2612.00923)) and ADROIT ([arXiv:2611.38197](https://arxiv.org/abs/2611.38197)) both hand the physics to established deterministic codes.
- Maier et al. ([arXiv:2611.41264](https://arxiv.org/abs/2611.41264)) edit network weights after training and keep an edit only if it improves fits with known truth. Bal et al. ([arXiv:2612.00181](https://arxiv.org/abs/2612.00181)) apply the same idea to generator systematics in taggers.
- Usovitsch ([arXiv:2612.01580](https://arxiv.org/abs/2612.01580)) has the first frank record of agent errors in a frontier calculation (11,515 diagrams).
- Devoto et al. ([arXiv:2611.33279](https://arxiv.org/abs/2611.33279)) compared LLM-written NNLO subtraction code against human code, but gave no verdict.

**LFU and $b\to c$ flavor (cooling).**
- Two independent NNLO $B_c$ form-factor papers appeared: Tao et al. ([arXiv:2611.34263](https://arxiv.org/abs/2611.34263)), with $R(J/\psi)=0.2836$ between lattice and LHCb, and Shi ([arXiv:2611.40172](https://arxiv.org/abs/2611.40172)).
- Serao et al. then roughly halved the preferred R(D*) enhancement.
- The radiative sector stays SM-like: $B^0\to\rho^0\gamma$ gives $S=-0.86\pm0.51\pm0.12$ ([arXiv:2611.40150](https://arxiv.org/abs/2611.40150)).

**GPD identifiability (heating).** Three papers in a week agree that GPDs are not uniquely determined pointwise:
- Čuić et al. ([arXiv:2611.34631](https://arxiv.org/abs/2611.34631)) turn the shadow-GPD problem from non-invertible into ill-conditioned.
- Yu et al. ([arXiv:2611.37868](https://arxiv.org/abs/2611.37868)) reach the same conclusion with an exactly solvable pixel-grid approach.
- Cloët et al. ([arXiv:2612.00206](https://arxiv.org/abs/2612.00206)) quantify it: at LO, CFFs fix only ~15% of the u−d variation; at NLO they fix the input up to the D-term shape.

**ML interpretability with null controls (steady).** Neeraj et al. ([arXiv:2611.35801](https://arxiv.org/abs/2611.35801)) find that the Particle Transformer uses IRC-safe information but does not encode it in an IRC-safe way. This is the same class of failure Bonnet-Guerrini found in a jet foundation model on 11-23.

## Turning points

- **$\mathcal{O}(\alpha^2)$ QED is not where the $V_{ud}$ uncertainty budget hides.** Cao et al. ([arXiv:2611.34804](https://arxiv.org/abs/2611.34804)) cut the neutron radiative-correction uncertainty 70×. Crosas et al. ([arXiv:2612.02397](https://arxiv.org/abs/2612.02397)) independently agree: the Z-independent terms move $V_{ud}$ only at ~10⁻⁵, while $\alpha^2 Z$ terms matter even for the neutron. The floor stays nuclear, at Novario's ~6×10⁻⁴ contact-term limit.
- **BaBar disagrees with itself on R(D*).** Its two tags differ by χ²≈18 on 2 dof. Adding the new tag moves the preferred left-handed enhancement from 13.6% to 6.4%, and both dispersion models now include the SM. This is BaBar's second internal split this month, after the ISR ππ split that still hangs over HVP.
- **The LEP archive is reopened.** Ko et al. ([arXiv:2611.35115](https://arxiv.org/abs/2611.35115), [arXiv:2611.35105](https://arxiv.org/abs/2611.35105)) measure a jet-free bottom-flux observable on DELPHI 1994 open data, converted to EDM4hep. At 10.6% relative precision it shows feasibility rather than settling the heavy-quark $A_{FB}$ tension. An FCC-ee ParT-tagged route followed ([arXiv:2612.01431](https://arxiv.org/abs/2612.01431)).

## Open questions

- **ATLAS 3.5σ instanton-like excess.** It still has no look-elsewhere treatment. Capolupo et al. ([arXiv:2612.01255](https://arxiv.org/abs/2612.01255)) find that narrow dark-shower portals fall short of the required rate at NLO. A broad scalar reaches the rate but pushes events out of the charged-track window.
- **The 248 keV LZ event.** New models keep omitting solar capture, the bound that killed September's consensus higgsino: Biondini ([arXiv:2611.34438](https://arxiv.org/abs/2611.34438)) and Fang ([arXiv:2611.35653](https://arxiv.org/abs/2611.35653)) do not mention it, though Li ([arXiv:2611.33787](https://arxiv.org/abs/2611.33787)) lists it as a test. LZ's own calibration ([arXiv:2611.41671](https://arxiv.org/abs/2611.41671)) finds nuclear-recoil fluctuations larger than current models describe. Watch whether that feeds back into readings of the event.
- **PTA phase transition.** Tasillo ([arXiv:2611.35099](https://arxiv.org/abs/2611.35099)) finds the preference clears 3σ only if binaries take more than ~5 Gyr to harden, close to Bringmann's 6.5 Gyr from 11-19. The choice of GW template shifts the inferred scale by more than an order of magnitude.
- **Toponium.** Desai ([arXiv:2611.36746](https://arxiv.org/abs/2611.36746)) and Huss ([arXiv:2612.00159](https://arxiv.org/abs/2612.00159)) both leave untested the pseudoscalar interference that Djouadi et al. showed any toponium-plus-A fit must include.
- **Light-meson structure.** Chen ([arXiv:2611.40963](https://arxiv.org/abs/2611.40963)) gives the third argument against reading X(2370) as a glueball. Klempt ([arXiv:2612.02392](https://arxiv.org/abs/2612.02392)) finds a 12% extra component in the η′, at 3.2σ from decays alone and 4.0–6.5σ with transition form factors.
- **Bound dineutron claim** ([arXiv:2612.01361](https://arxiv.org/abs/2612.01361)). The claim is extraordinary and rests on background-subtracted activity. Watch for replication.

## Recurring references

- **[arXiv:2611.34888](https://arxiv.org/abs/2611.34888):** look-elsewhere review, the anchor for all significance arguments.
- **[arXiv:2611.38131](https://arxiv.org/abs/2611.38131):** LHC search-coverage map, the programme-level trials denominator.
- **[arXiv:2612.02076](https://arxiv.org/abs/2612.02076):** R(D*) consistency audit.
- **[arXiv:2611.34804](https://arxiv.org/abs/2611.34804), [arXiv:2612.02397](https://arxiv.org/abs/2612.02397):** the agreeing $\mathcal{O}(\alpha^2)$ β-decay pair.
- **[arXiv:2611.34631](https://arxiv.org/abs/2611.34631):** GPD ill-conditioning, cited by both later GPD papers.
- **[arXiv:2611.41668](https://arxiv.org/abs/2611.41668), [arXiv:2611.41264](https://arxiv.org/abs/2611.41264):** gated-agent and accept-only-if-better editing templates.
- **[arXiv:2611.34263](https://arxiv.org/abs/2611.34263):** NNLO $B_c$ baseline.
- **[arXiv:2611.35105](https://arxiv.org/abs/2611.35105):** DELPHI open-data $\sin^2\theta_{\rm eff}$ extraction.
