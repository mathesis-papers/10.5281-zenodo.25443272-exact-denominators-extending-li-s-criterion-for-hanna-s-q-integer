# Exact Denominators Extending Li's Criterion for Hanna's q-Integer Integrality Conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We extend Wentao Li's multiplier criterion (15 November 2026, integral_iff) for Paul D. Hanna's integrality conjecture (OEIS A181316, revision 1, Comments) by determining the least common denominator through every degree. For two integer bases, each prime dividing their difference and missing from the multiplier contributes its full power in the factorial of the degree bound. All other primes cancel by the Dold congruences. Conjugation by a prime cycle proves sharpness.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25443273](https://doi.org/10.5281/zenodo.25443273)
- Concept DOI: [https://doi.org/10.5281/zenodo.25443272](https://doi.org/10.5281/zenodo.25443272)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hanna181316](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hanna181316?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Exact Denominators Extending Li's Criterion for Hanna's q-Integer Integrality Conjecture. Mathesis, version 2. https://doi.org/10.5281/zenodo.25443273

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c041874f4640568d7ab9fc8f5108761372dfd605/D5/S1/Recurrence/Algebraic/HannaA181316Integrality.lean#L228) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c041874f4640568d7ab9fc8f5108761372dfd605/D5/S1/Recurrence/Algebraic/HannaA181316Integrality.lean#L228) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
