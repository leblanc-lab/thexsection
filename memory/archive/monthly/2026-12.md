# The Cross Section: Rolling synthesis, month ending 2026-12-31

December was a month of **audits and closures**. Several headline anomalies lost their interpretations:

- MARVEL's Migdal claim was refuted twice.
- The 20 GeV Fermi-LAT excess turned out to be bubble-shaped.
- Helium's 9σ gap was explained by QED.
- R(D*) softened toward the SM.

The one anomaly still standing, LZ's lone event, had its energy revised out from under its models. Neutrino mass ordering reached a nominal ~3.8–3.9σ, but that figure is conditional on its assumptions. Multi-loop infrastructure closed several long-open pieces and began bypassing master integrals entirely. Agents gated by deterministic checks moved from demos to citable results.

## Running themes

- **Anomalies meet cross-checks (heating → resolving).**
  - MARVEL: the signal shrank elevenfold ([arXiv:2612.14006](https://arxiv.org/abs/2612.14006)), then was independently refuted ([arXiv:2612.27371](https://arxiv.org/abs/2612.27371)).
  - 20 GeV Fermi-LAT excess: real, but its morphology follows the Fermi bubbles ([arXiv:2612.15648](https://arxiv.org/abs/2612.15648)).
  - LZ event: still drawing models, but its recoil moved from 248 to 230 keV ([arXiv:2612.25030](https://arxiv.org/abs/2612.25030)). Most templates still cite 248 keV and stay silent on solar capture.
- **Neutrino mass ordering (heating, caveated).**
  - Beccaria et al. quote 3.8σ ([arXiv:2612.18488](https://arxiv.org/abs/2612.18488)).
  - Adding a fourth (sterile) neutrino drops normal ordering below 2σ ([arXiv:2612.23152](https://arxiv.org/abs/2612.23152)), a degeneracy later reproduced ([arXiv:2612.39111](https://arxiv.org/abs/2612.39111)).
  - NuFit 7.0 reaches Δχ²≈14 only with external atmospheric χ² tables ([arXiv:2612.27390](https://arxiv.org/abs/2612.27390)).
  - Capozzi et al.'s 3.9σ falls to 1.0σ without JUNO and atmospheric data ([arXiv:2612.34662](https://arxiv.org/abs/2612.34662)).
- **Loop and precision infrastructure (heating).**
  - Early month: the Higgs-factory stack filled in (H→bb̄, the b-quark weak mixing angle, C-parameter at N⁴LL).
  - Late month: four-loop DGLAP closed ([arXiv:2612.35710](https://arxiv.org/abs/2612.35710)) and the two-loop six-point master integrals were completed ([arXiv:2612.39333](https://arxiv.org/abs/2612.39333)).
  - Year-end: methods appeared that sidestep the master-integral bottleneck ([arXiv:2612.49138](https://arxiv.org/abs/2612.49138), [arXiv:2612.45428](https://arxiv.org/abs/2612.45428)).
- **Agents behind deterministic gates (heating → established).** The pattern is the same all month: the LLM proposes, and code or proofs verify.
  - Early examples: DiaGen and FeynFacet; Usovitsch's error log for an 11,515-diagram calculation ([arXiv:2612.01580](https://arxiv.org/abs/2612.01580)).
  - Mid-month: HEPmate ([arXiv:2612.31523](https://arxiv.org/abs/2612.31523)).
  - The pattern produced a citable physics result (the CANON bases behind the six-point masters) and a Lean-verified kernel ([arXiv:2609.34069](https://arxiv.org/abs/2609.34069)).
- **Uncertainty and inference audit (steady; shifting from diagnosis to replacement tools).** The audit spread across GPD identifiability, PDF "error on errors" and ν–nucleus modelling ([arXiv:2612.24810](https://arxiv.org/abs/2612.24810)). Concrete fixes followed:
  - L_MS replacing the biased L_Eff likelihood ([arXiv:2612.17778](https://arxiv.org/abs/2612.17778));
  - enlarged top b-jet bands ([arXiv:2612.45465](https://arxiv.org/abs/2612.45465)).
- **Resonance-pole scrutiny (emerging late).**
  - Colangelo's takedown of a bootstrap tetraquark ([arXiv:2612.36064](https://arxiv.org/abs/2612.36064)) set the standard for such claims.
  - Λ(1405) pole labels proved undetermined by current lattice data ([arXiv:2612.47609](https://arxiv.org/abs/2612.47609)).
- **Fading threads.**
  - GW phase-transition fragility is cooling: fixes are arriving, and local thermal equilibrium (LTE) is being retired as a wall-velocity assumption ([arXiv:2612.34293](https://arxiv.org/abs/2612.34293)).
  - Axions are steady: NEON's ²³Na window was replicated ([arXiv:2612.07392](https://arxiv.org/abs/2612.07392)).

## Turning points

- **R(D*) softened, then got a baryonic anchor.**
  - BaBar's two tags disagree; including the new one brings the SM inside both dispersion-model intervals ([arXiv:2612.02076](https://arxiv.org/abs/2612.02076)).
  - Meinel's SM R(Λc)=0.3131±0.0085 agrees with LHCb ([arXiv:2612.50954](https://arxiv.org/abs/2612.50954)).
- **Helium 2³S₁ gap closed** by an mα^{15/2} term ([arXiv:2612.29281](https://arxiv.org/abs/2612.29281)). Fifth-force models motivated by the gap lose their basis.
- **LZ recoil revised to 230 keV.** The efficiency and likelihood are public, so all earlier fits need redoing.
- **Turner window closed for proton coupling** using reactor data, independent of cosmology ([arXiv:2612.18856](https://arxiv.org/abs/2612.18856)).
- **B-lifetime sign flip.** NLO dimension-7 penguin terms move τ(B⁺)/τ(B_d) by −1.04% ([arXiv:2612.13055](https://arxiv.org/abs/2612.13055)).
- **J-PARC E42 H-dibaryon.** A ΛΛ structure at 2250.6 MeV with 5.6σ global significance ([arXiv:2612.40369](https://arxiv.org/abs/2612.40369)). This is a new thread.
- **Cold quark matter at N³LO**, the first new order since 1977 ([arXiv:2612.27161](https://arxiv.org/abs/2612.27161)).

## Open questions

- **LZ.** Does any interpretation survive both the 230 keV input and solar capture? Competing spectral tests:
  - the anapole model's 92 keV dip ([arXiv:2612.48187](https://arxiv.org/abs/2612.48187));
  - IRIS's June/December modulation.
- **Ordering.** Will collaborations release atmospheric likelihoods? Are NuFit's internal tensions resolved? Quote every ordering σ with both caveats: three flavours only, and external likelihood tables.
- **HVP inputs.** The split persists:
  - BaBar ISR ππ on the exclusive side;
  - BESIII high on inclusive R ([arXiv:2612.02650](https://arxiv.org/abs/2612.02650));
  - a CMD-3 dependence ([arXiv:2612.37673](https://arxiv.org/abs/2612.37673));
  - data-driven charm moments ~3σ below theory below 4.8 GeV ([arXiv:2612.41295](https://arxiv.org/abs/2612.41295)).

  BaBar now has two internal splits this month; watch for a collaboration response.
- **$t\bar t$ threshold.** A public off-shell toponium generator exists ([arXiv:2612.46392](https://arxiv.org/abs/2612.46392)), but no refit of the threshold excess yet. Djouadi's interference requirement is still untested.
- **ATLAS 3.5σ instanton-like excess.** It still lacks a look-elsewhere treatment. The proposed test is the D⁰→Kπ rate per thousand signal events: ~23 if charm is always present, ~3 if mass-suppressed ([arXiv:2612.25277](https://arxiv.org/abs/2612.25277)).
- **H-dibaryon.** Only a Breit–Wigner fit is reported, and production occurs inside a nucleus. Watch for coupled-channel and cusp reanalyses.
- **Λ(1405).** The proposed lattice ensemble would separate singlet from octet assignments.
- **C₉: charm loop or Z′?** Both beat the SM by ~7σ in a joint fit ([arXiv:2612.28213](https://arxiv.org/abs/2612.28213)).
- **Low αs.** The Z-pole shape fits keep confirming the low value. Meanwhile, τ decays give 0.1176 ([arXiv:2612.48507](https://arxiv.org/abs/2612.48507)).

## Recurring references

- [arXiv:2612.25030](https://arxiv.org/abs/2612.25030): LZ efficiency and 230 keV revision
- [arXiv:2612.27390](https://arxiv.org/abs/2612.27390), [arXiv:2612.23152](https://arxiv.org/abs/2612.23152): ordering and its caveats
- [arXiv:2612.02076](https://arxiv.org/abs/2612.02076), [arXiv:2612.50954](https://arxiv.org/abs/2612.50954): LFU state of play
- [arXiv:2612.27371](https://arxiv.org/abs/2612.27371): Migdal refutation
- [arXiv:2612.29281](https://arxiv.org/abs/2612.29281): helium gap closed
- [arXiv:2612.35710](https://arxiv.org/abs/2612.35710), [arXiv:2612.39333](https://arxiv.org/abs/2612.39333): closed multi-loop references
- [arXiv:2612.31523](https://arxiv.org/abs/2612.31523), [arXiv:2609.34069](https://arxiv.org/abs/2609.34069): verifier-gated agent templates
- [arXiv:2612.17778](https://arxiv.org/abs/2612.17778): inference-audit replacement tool
- [arXiv:2612.36064](https://arxiv.org/abs/2612.36064): bootstrap scrutiny standard
- [arXiv:2612.40369](https://arxiv.org/abs/2612.40369): H-dibaryon anchor
