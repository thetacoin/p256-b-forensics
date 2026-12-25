# Tensor-level comparison — maximal scope

Target: instantiate the Simultaneous adelic comparison (simultaneous_main.tex, family 385,
Dec 14 2026) at tensor level over K = Q(zeta_3), on session tensors, with every claim
computed and tiered. Source of truth: L96-98 (headline inequality), L123-185 (§A1 placed
tensors, tensor functionals), L215-234 (thm:A3: P_lambda(T) <= H(T); sum_p E[H - P] <=
lambda * h_inf(T)), L109-111 (matrix regime = Smith denominator arithmetic), §B4/B5 (cone
values, entropy bound), §C (probes), L400+ (record cost of polynomials).

## Done (Tier A, computed)
- M0  Paper pulls + structure map: atg_main.tex (428 KB), adelic_main.tex (864 KB),
      simultaneous_main.tex (571 KB), contents.md, lean382.md, lean385.md.
- M1  Scalar equality and strict matrix on Q: s45 (ideal table, product form over K,
      diff 0.000e+00), s47 (paper's scalar equality exact at lambda = 0.5/1/2; strict
      diag(49, 803819) case; lambda -> inf lands on log 4 = rank-mod-p limit).
- M2  K-weighted local loss, 2-point placement (matrix regime), s48:
      h_inf(Y) = h_inf(E) = 0.5 log 6 = 0.895880 (closed forms, embedding formula);
      W(unit triangle) = 3/2 and W*log2 6 = 3.8774 = certified w1 (unit bridge);
      split place 7 carries n_v = 1/2 x 2, inert 803819 carries n_v = 1; weighted sum
      = 1.366090 (lam = 1) <= 13.597129 = lam*h_inf, and the K-sum collapses to the Q-level
      s47 values to < 1e-12. Splitting neither double-counts nor dilutes.
- M2b Observation (computed, trivial): Y and E have all-unit entries -> zero local loss at
      every finite place -> the 3-site session tensors SATURATE the comparison exactly.

## Open (ordered by difficulty, each with success criterion)
- M3  Probability law for 3-site tensors (§B4 cone values, §B5 entropy bound, def:ultra L1116).
      Needed only when entries share a prime across sites or when the law is run explicitly.
      Criterion: compute sum_p E_{lambda,p}[H(Y) - P_lambda(Y)] for p <= 100 on D_123(6) and
      confirm <= lambda * 0.895880. Blocker: the law is built via ultrafilter limits, not an
      explicit formula; fallback = support-level bounds (the theorem only needs support
      inequality + induced place distribution, which IS explicit: (n_w)_w|p).
      Fallback criterion (weaker, still Tier A): verify the induced-distribution statement
      numerically for K = Q(zeta_3): place weights (1/2, 1/2) at split p, (1) at inert p.
- M4  Shared-prime 2-point tensors (contraction regime, L151-154) — CLOSED (s49): W(singleton) = 0, W(unit pair) = distance, quadrature-verified; same-point contraction trace 803868 = 2²·3·13·5153 with prime support disjoint from {7, 803819}, contraction cost log c − log‖T‖_F = 6.096e-05 (exact rational check); distinct-point restrictions additive-valued ([[7,7],[1,1]], v₇ = 1,1,0,0). STRUCTURAL FINDING: shared prime across legs (T′ = diag(49, 7)) → rank mod 7 = 0 → Smith denominator collapses → raw term diverges linearly (~λ log 7) — the probability law of §4–5 is what regularizes shared-prime tensors, so M3 has a named job.
- M5  Record cost of polynomials (§C probes, L400+: cost depends only on the least rescaled
      valuation of nonconstant coefficients). Criterion: instantiate on a linear polynomial
      over Z[omega] (e.g. f(x) = 7x + (1 - 2*omega)) and read off the least rescaled
      valuation; compare with the pi_7 height 0.972955 (s46).
- M6  Bridge to the Lean gap (lean382.md L24: general tensor bounds and adelic comparison of
      Hodge filtrations are NOT in the formalization). The session's certified numerical
      checks (s47/s48) are an external verification artifact in exactly the uncovered zone;
      optional endpoint: write a Comparator-style statement of eq:A-height for T = diag(49, 803819).

## House rules carried forward
- Every numeric claim cites a command in log.md; artifacts in artifacts/.
- Tiers: A computed / B external match / C consistent / D numerology (never load-bearing).
- Null model before any pattern claim; timebox hung tactics; assertions arbitrate (hex
  literals on-curve-checked; decimal recalls distrusted).
- Verdict on N: UNSUPPORTED (0.9), unchanged through every step.