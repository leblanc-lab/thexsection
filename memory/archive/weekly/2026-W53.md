# The Cross Section: weekly synthesis, week ending 2026-12-31

This holiday-thinned week (digests on 12-25, 12-30 and 12-31) brought one headline claim: J-PARC E42's 5.6σ global H-dibaryon observation. Everything else was a consolidation of methods under scrutiny. Last week's Colangelo takedown of a bootstrap tetraquark now shapes how every new bootstrap or pole result is read. The Λ(1405) two-pole question became a concrete, testable lattice proposal within two days. Integral technology kept attacking the master-integral and boundary-constant bottleneck from several directions. Top-quark Monte Carlo got both a toponium generator and an argument that its uncertainties are too small. Agent and ML work kept being judged by whether it holds up on real data or formal checks.

## Running themes

- **Bootstrap and pole results under optimizer scrutiny (heating).**
  - Albert et al. ([arXiv:2612.39789](https://arxiv.org/abs/2612.39789), [arXiv:2612.41357](https://arxiv.org/abs/2612.41357)) find a large-N ρ whose Regge trajectories were never imposed, with a slope that matches the lattice string tension. The authors call the maximization principle a conjecture.
  - Correia et al. ([arXiv:2612.45479](https://arxiv.org/abs/2612.45479)) turn Froissart–Martin into a rigorous finite-energy bound, showing TeV pp scattering is far from asymptotic. Their extremal amplitude's diffractive minima and spin towers still need the same scrutiny.
  - Lyu et al. ([arXiv:2612.46026](https://arxiv.org/abs/2612.46026)) report a quasivirtual pole pair near the J/ψJ/ψ threshold, using HAL QCD at the physical pion mass.

- **Λ(1405) pole assignment (heating fast).**
  - Ji et al. ([arXiv:2612.47073](https://arxiv.org/abs/2612.47073)) show that two chiral paths to the same SU(3) limit swap the singlet/octet labels of the two poles.
  - Kim et al. ([arXiv:2612.47609](https://arxiv.org/abs/2612.47609)) show that current lattice lines cannot distinguish the two cases. Both fit the 14 D200 levels with χ² = 16.11.

- **Past the master-integral bottleneck (heating).**
  - Region finding became a polynomial critical-point problem (Benedek et al. [arXiv:2612.39906](https://arxiv.org/abs/2612.39906); Novichkov [arXiv:2612.41201](https://arxiv.org/abs/2612.41201)), with new hidden regions found.
  - Xu's master-free subtraction ([arXiv:2612.45428](https://arxiv.org/abs/2612.45428)) computed a two-loop triple-Higgs contribution with exact masses in 57 minutes on a laptop.
  - Henn's UNICA ([arXiv:2612.49138](https://arxiv.org/abs/2612.49138)) fixes boundary constants without a canonical basis. It handles 245 nonplanar three-loop diboson integrals and runs faster than AMFlow in most tests.
  - Tang et al. ([arXiv:2612.48359](https://arxiv.org/abs/2612.48359)) write canonical equations only for the Laurent coefficients an amplitude needs.

- **Top Monte Carlo and its error bars (steady to heating).**
  - Buonocore et al. ([arXiv:2612.46392](https://arxiv.org/abs/2612.46392)) provide public POWHEG toponium generators for off-shell tops. They sit under the tt̄ threshold excess, which CMS confirmed in a second channel and November recast as an interference fit.
  - Frederix ([arXiv:2612.45465](https://arxiv.org/abs/2612.45465)) argues that b-jet-dependent NLO tt̄W uncertainties are underestimated, from ±8% to ±11–12% in the two-b-jet band.
  - Frixione et al. ([arXiv:2612.46139](https://arxiv.org/abs/2612.46139)) push negative weights below 1%.

- **LZ event interpretations (steady).**
  - Two exothermic-DM fits land nearby, at m ≈ 70–100 GeV and δ ≈ 780–865 keV (Ghorbani [arXiv:2612.40034](https://arxiv.org/abs/2612.40034); Liu et al. [arXiv:2612.41196](https://arxiv.org/abs/2612.41196)). Ghorbani also runs the solar-capture/IceCube check that most templates skip.
  - The anapole fit by Gamboa et al. ([arXiv:2612.48187](https://arxiv.org/abs/2612.48187)) now uses NEST reconstruction.

- **Agents and ML on real data or formal checks (steady).**
  - Jha et al. ([arXiv:2609.34069](https://arxiv.org/abs/2609.34069)) ran a Lean-verified Geant4→CUDA search. Certificates raised the pass rate from 55% to 90%, one kernel beat Celeritas by 14.9%, and the checks caught extra random-number draws.
  - MLCollider ([arXiv:2612.46391](https://arxiv.org/abs/2612.46391)) has agents reproduce a human BDT's cuts.
  - Two results were honest about failure on real data. Cleeve et al. ([arXiv:2612.45466](https://arxiv.org/abs/2612.45466)) could not reproduce MicroBooNE's space-charge map. Jumawan et al. ([arXiv:2612.46868](https://arxiv.org/abs/2612.46868)) found a false discovery from the "Generate" background method in ATLAS Open Data.

## Turning points

- **H-dibaryon claimed.** J-PARC E42 ([arXiv:2612.40369](https://arxiv.org/abs/2612.40369)) reports a ΛΛ structure at 2250.6 ± 1.5 MeV, Γ = 9.4 MeV, with 5.6σ global significance. It sits just below the ΞN threshold. This is the first such claim on a decades-old target.
- **Λ(1405) made decidable.** Kim et al. name the ensemble that would settle the singlet/octet question: (m_π, m_K) = (270, 515) MeV with L = 6 fm, where the two predictions differ by 2.6–2.7 MeV.
- **Boundary constants without a canonical basis.** UNICA removes what the 12-31 digest called the remaining bottleneck once differential equations exist.
- **Toponium tooling exists.** Future refits of the tt̄ threshold excess now have a public off-shell generator.

## Open questions

- **H threshold treatment.** Does the H-dibaryon survive a fit that handles the ΞN threshold properly? The abstract reports only a Breit–Wigner fit, and production happens inside a carbon nucleus. Watch for theory responses and independent checks.
- **Bootstrap artifacts.** Which features of the Albert et al. ρ survive Colangelo-style tests for optimizer artifacts?
- **LZ event energy.** Both exothermic abstracts still cite "248 keV", against NEST's revised 230 keV. Ghorbani does not say which energy its likelihood uses.
- **Anapole low-recoil test.** The anapole model predicts about 16 events at 15–200 keV for each one at 200–270 keV. This is the low-recoil test for LZ.
- **Toponium impact numbers.** Buonocore et al. promise an impact study but give no numbers yet.
- **Charm moments.** Beltran et al. ([arXiv:2612.41295](https://arxiv.org/abs/2612.41295)) find data-driven charm moments ~3σ below both pQCD and lattice. The shortfall is localized to open charm below 4.8 GeV, where BESIII R measurements could settle it.
- **Three-loop π form factor.** Chen et al. ([arXiv:2612.48692](https://arxiv.org/abs/2612.48692)) give the γγ*→π hard function at three loops. It awaits comparison with Feng et al.'s N³LO result from 12-24.
- **R(D\*) tools.** R(D\*) remains the surviving flavor tension, but this week brought fits and angular tools rather than data (Huang et al. [arXiv:2612.48088](https://arxiv.org/abs/2612.48088); Das et al. [arXiv:2612.48819](https://arxiv.org/abs/2612.48819)).

## Recurring references

- [arXiv:2612.40369](https://arxiv.org/abs/2612.40369): the H-dibaryon claim, the anchor for any follow-up.
- [arXiv:2612.41357](https://arxiv.org/abs/2612.41357), [arXiv:2612.39789](https://arxiv.org/abs/2612.39789): the large-N ρ bootstrap; read against the Colangelo caution.
- [arXiv:2612.47073](https://arxiv.org/abs/2612.47073) and [arXiv:2612.47609](https://arxiv.org/abs/2612.47609): the Λ(1405) pair, cross-referenced on consecutive days.
- [arXiv:2612.45428](https://arxiv.org/abs/2612.45428) and [arXiv:2612.49138](https://arxiv.org/abs/2612.49138): routes around master integrals and canonical bases.
- [arXiv:2612.46392](https://arxiv.org/abs/2612.46392), [arXiv:2612.45465](https://arxiv.org/abs/2612.45465): toponium generator and top-uncertainty audit.
- [arXiv:2612.40034](https://arxiv.org/abs/2612.40034), [arXiv:2612.41196](https://arxiv.org/abs/2612.41196), [arXiv:2612.48187](https://arxiv.org/abs/2612.48187): LZ interpretations.
- [arXiv:2609.34069](https://arxiv.org/abs/2609.34069): verified agent output, the reference case on the verifiable side of November's line.
