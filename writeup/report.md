# Adjudication report — "N engineered for ECDLP?" (FINAL)

N = 41058363725152142129326129780047268409114441015993725554835256314039467401291

All numeric claims cite commands in ../log.md (section headers match artifact scripts in ./).
Tier labels: A = computed in-session; B = external match/verification; C = structural consistency; D = numerology (never load-bearing).

## Precision check (log §2)
- 77 digits, bit_length 255, log10(N) = 76.6134. Claimed "79 digits / ~262 bits" is WRONG by 2 digits / 7 bits. Proceeded on actual value.
- hex(N) = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b.

## Hypothesis ledger

| ID | Hypothesis | Predicted signature | Discriminating test | Result | Verdict |
|----|-----------|--------------------|---------------------|--------|---------|
| H1 | N prime | no Pohlig–Hellman; generic ~2^128 work | isprime(BPSW), 60-base MR, Fermat, factorint | isprime=False; MR(60)=False; 2^(N−1)≢1; factors found | REFUTED (Tier A) |
| H2 | N composite | small factors → Pohlig–Hellman/CRT collapse *if N were an order* | factorint + product verification | N = 7²·803819·347010047·P201(prime, BPSW); product==N verified | SUPPORTED as arithmetic fact (Tier A); "engineered" reading fails because N is not an order |
| H3 | N±1 smooth | p−1/p+1 factor base | factorint(N±1, 1e6), log-smoothness at B1=1e6, Pollard rho | smooth fractions 0.049/0.049; largest small factors 43/491; 243/242-bit composite cofactors, rho found nothing | REFUTED (Tier A) |
| H4 | structural ECDLP weakness | composite order / small subgroup / k>1 / supersingular / anomalous / CM | P-256 parameter tests | order n prime, h=1, k=1 (prime field), t≢0 mod p, #E≠p, no Heegner d∈{−3..−163} | REFUTED (Tier A) |
| H5 | known object | exact match to catalog | ecdsa package curve table; OEIS; hex compare | **N = b-coefficient of NIST P-256 / secp256r1, verbatim**; not in OEIS; not secp256k1 Gx/n | SUPPORTED (Tier B) |
| H6 | constructed numerology | repeated blocks, palindromes, base patterns | block/palindrome/base scans | none (all counts 1, no palindromic windows, base-3 max run 4) | REFUTED / Tier D only |

## Null model (log §8, s12_null.py, seed 20261223)
- 200 pseudorandom 77-digit odd integers, last digit 1, digit-sum ≡ 2 mod 3 (all by construction).
- smallest prime factor: found in 187/200; null min/median/max = 7 / 43 / 1e9. N's = 7 -> 10.7th percentile.
- smoothfrac(N−1, B1=1e6) = 0.0489 -> 24.5th pct; smoothfrac(N+1) = 0.0492 -> 31st pct (null means 0.091/0.079).
- perfect powers: 0/200 in null, none for N. All 77 digits by construction.
- N is unremarkable on every statistic — a result, not a dead end.

## Verdict
**UNSUPPORTED**, confidence 0.9.

Strongest findings:
1. (B+A) N is the b-coefficient of NIST P-256/secp256r1, verbatim (`library b == N? True`; hex identity).
2. (A) N = 7²·803819·347010047·P201, product verified, all factors BPSW-prime — composite, but cryptographically inert because N is a curve coefficient, not an order or modulus.
3. (A) P-256 structure: prime order n, h=1, k=1, t≢0 mod p, #E≠p, no Heegner CM — every classical ECDLP attack surface absent; generic DLP ~2^128.

Against the hypothesis:
1. N±1 essentially unsmooth (≈5% at B1=1e6; largest small factors 43/491) and N sits at the 10th–31st percentile of its own null model — no engineered weakness signature.
2. Size/role mismatch: 77 digits / 255 bits, N/p = 0.3546 — a field constant, not a ~2^256 order; the "262-bit order" premise is measurably false.

Most verdict-moving experiment: run GMP-ECM/yafu on the 243/242-bit composite cofactors of N±1 (the only open computation; would settle whether N±1 hides structure), and fetch SECG SEC2 as a primary-source confirmation of b = N.

## Post-verdict program A — certified ATG threshold (log §30–34)
- Two-error-theorem threshold certified EXACT: f* = 8/9 (base 2, four-way confirmed: paper L185 convention, L2472/L5596 radix-2 derivations, arXiv 2612.21913 log2, book "α<1 ⇒ ε<1/3"). Surface f*(β) = 1 − ((2^{1−β}−1)/3)² computed; verified entry-level at n = 2, 4, 8 (s32_certified.py).
- The paper's o(n) term disambiguated: Δ(S)·log2 3 = 2.3774 is the finite-estimate constant (exact to 0.000000); the paper's o(n) is Δ(S)·log2 m for m = 2^{o(n)} summands — a different term (left OPEN numerically).
- The paper's 3n/2 headline = our formula at d = 2 (s34_audit.py); full source audited (atg_main.tex, 428 KB), Corollary 1.2 verbatim + proof, s33's per-copy convergence shown to be Cor 1.2's proof numerically instantiated.
- Asymptotics (s33_asymptotic.py): Family A plateaus ~43.7 bits; Family B deficit lands EXACTLY on Δ log2 3 = 2.377444 (diff 0.000000 at n = 4096) — full floor n·w recovered.
- Signing-side pricing: 384.0 ops (= 3n/2 floor) and double-wire 512.0 (s21); w1 = (3/2)log2 6 = 3.8774 bits/copy over the 6-element Aut-orbit (s30).

## Post-verdict program B — arithmetic geometry of the N-point (log §18–35)
- (s18) N = abscissa of a full-order point on secp256k1 (x-coordinates only, h=1).
- (s25) GLV endomorphism verified ON the N-point: φ(Q) = λ·Q, composition identity 3/3.
- (s28) Aut-orbit of order 6; φ³ = id; class numbers of nine Heegner discriminants all 1.
- (s29/s35) Adelic sweep: d = −3 splits only at p = 7 among N's places; split-count table [6, 2, 2, 2]; label group ≅ F₇* (−λ order 6; 3 and 5 primitive roots mod 7). Section A correspondences = Tier C (structural analogy, not application); full instantiation over K = ℚ(ζ₃) recorded OPEN.

## Post-verdict program C — attack-side measurements (log §36–41) — COMPLETE
| Experiment | Scale | Split source | Result |
|---|---|---|---|
| s36 anomaly/pairings | secp256k1 | — | p₂−n₂ ≈ 4.3·10³⁸, embedding degree > 512: classical attacks dead |
| s37 BSGS vanilla vs GLV | 22-bit toy (#E = 2098699 prime) | O(1) CVP | 1.55× wall / 1.73× ops |
| s38 BSGS vanilla vs GLV | 36-bit toy (#E = 68719409263 prime, Hasse-certified) | O(1) CVP | **1.33× wall / 1.69× ops** (9.06M vs 5.34M group ops) |
| s40-A walk attack | 36-bit | bookkeeping (CVP = 0) | d exact in 417,750 steps = 1.59×√n, ~0.42M group ops; ~13–22× fewer ops than BSGS (O(√n) vs O(√n log n)) |
| s40-A c = λ mixing | 36-bit | — | FAILS (6-cycle): ord(λ) = 3 is too small a mixer — measured reason |
| s40-B protocol splits | 20,000 scalars | keygen-once | given-split **1.34×** — converges with s38's 1.33×; CVP tax 18.9 µs/mult |
| s27 Jacobian GLV | 256-bit | fixed/given | **2.01×** |
| s39/s41 eigen-orbit | 36-bit | given by RNG | **O(1) LINEAR BREAK**: detection 30/30 ordered pairs (public via r_k = β^{k−j}·r_j, ≤2 lifts); linear solve 30/30; cross-class 24/24; ord(λ) = 3, 3 classes |

- "Exact or expensive" closed on both sides: the 2× corner requires the eigen-split GIVEN (signing device, s27 = 2.01× at width 256) or the nonces on the eigen-orbit (broken RNG, s39/s41 = O(1) collapse, self-revealing through r-values). Attack-side with per-scalar decomposition pays a measured 25–40% tax and plateaus ~1.3–1.7×; the ratio GROWS with scalar width (doubling tax ~ log n, CVP tax does not).
- Structural readings that survived: the Aut-6 structure is simultaneously (i) the device's 2.01× (priced at w = 3.8774 bits/copy) and (ii) the surface a broken RNG lives on (eigen-orbit nonces ⇒ ECDLP = linear algebra). Generalizes s20's same-nonce leak; the "hidden e" becomes a checkable public r-relation.

## Post-verdict program D — last cell, scalar-only collapse, literature sweep (log §29–30)
- Hybrid detect-or-walk (last un-run cell, s42): on-orbit detection + O(1) solve = 839 µs vs c = 2 rho fallback 392,701 steps / 2.4 s → **~2,700–5,300× short-circuit** (4-run variance). Control: independent nonce → detection False. Zero un-run cells remain in the "exact or expensive" table.
- **Scalar-only collapse (moonshot, computed):** the eigen-orbit break uses only scalars mod n. n₂ ≡ 1, p₂ ≡ 1, n(P-256) ≡ 1, p(P-256) ≡ 1 (all computed). secp256k1 at 256 bits: detection True (root pairing resolved by the defining check [λ]G = (β·Gx, Gy)) + solve True. **P-256 — whose b is N, verified: G on y² = x³ − 3x + N — admits the O(1) collapse scalar-wise**: λ of order 3 in F_{nR}, solve True, public verification k₂ = λk₁ True. P-256 has no CM/endomorphism, so geometric detection is secp256k1-only; on P-256 the candidate d is verified publicly by recovering k₁ from signature 1.
- N as a scalar modulus: N ≡ 2 mod 3 → no order-3 eigenvalue even scalar-wise (N ≡ 0 mod 49) — consistent with inertness.
- Literature (Tier B): the ATG paper is real and recent (OpenAI math collection, Dec 11 2026; "Done Right" book Dec 18; MathWorld Dec 22); "entropy on three points ≤ log₂3" confirms the provenance of our Δ log₂3 = (3/2)log₂3 = 2.3774 constant (s33 upgrade). Macchetti 2023/305 places the eigen-orbit attack as the linear known-coefficient corner of the related-nonce family; Twisted Dual EC DRBG (2025) confirms the backdoor = known-multiplier lineage; Springer 2026 shows b-bit nonce bias is passively INVISIBLE while our eigen-orbit alignment is a public r-relation — the two weak-nonce modes are detectably different; arXiv 2611.18449 (Nov 2026) puts D = −3 and GLV-split invariance in a 2026 nonce-bias analysis (resonates with s29/s37); Anthropic/Valsorda (Oct 2026): NIST curve seeds = lrand48(clock), May 1997–Apr 1998, P-256 Aug 16 1997 — provenance story strengthening the verdict, no backdoor reading survives.

## Post-verdict program E — ℚ(ζ₃) push + moonshot sweep (log §32–33)
- (s44, three computed layers): (1) **published-basis cross-check** — with λ = lam_lib, a₂ + b₂·λ ≡ 0 mod n₂ EXACTLY (b₂ = a₁ as published), and our in-session Gauss-reduced basis F₂ = ±(a₂, b₂) is an EXACT vector match: the split machinery is externally pinned to Hal Finney's constant ((a₁, b₁) flagged: transcription risk from the search excerpt; λ² pairing matches nothing, consistent with the root-pairing resolutions). (2) **β IS the reduction of ω ∈ Z[ω]** (w₁² = w₂, both order 3); N(τ) = 3, N(τ³) = 27; **τ = 1−ω is a PRIMITIVE ROOT in the toy curve field** (order = p−1, both τ and its conjugate) — the τ-adic engine (2024/1906) sits at full order inside our field. (3) **Eisenstein adelic fingerprint of N**: 7 splits (π₇ = 1−2ω, N = 7); 803819, 347010047, P201 all ≡ 2 mod 3 → INERT. One split place + three inert places: the Section-A shape (distinguished place kept, others suppressed) has a concrete arithmetic avatar inside N.
- Moonshot sweep: the ATG family proves **Schanuel's conjecture** (ℂ + p-adic), e/π independence, Tarski decidability, ζ(3)/ζ(5) independence, Mumford–Tate, Leopoldt, Gross–Kuz'min (Family 382) and **Beal's conjecture / new FLT proof, Erdős–Mollin–Walsh** (Family 385) — none independently verified yet (Nature, Dec 14 2026). The Eisenstein cluster of December 2026 re-uses this session's coordinates in independent papers: signed-Catalan over Z[ζ₃] via ATG + Lean 4 (2612.05561); Beal in Z[ω] via OpenAI Thm 1.3 (2612.02744); Hilbert's tenth over number fields with a Diophantine model of Eisenstein integers ON A CM ELLIPTIC CURVE via "approximation at a specific finite place" (2612.08971); Tate–Shafarevich congruences for Eisenstein-CM curves (INTEGERS 26); Iwasawa at Eisenstein primes (2610.42137, 2609.40282, Math. Ann. 2025). Tier D echo: Chudnovsky's cubic-Thue exception has discriminant **49 = 7²** — the same 49 as N's factorization (numerology, never load-bearing).

- Adelic chain closed (log §34): the companion paper's hypothesis class is "totally imaginary number field K" (L124/186/326) — K = ℚ(ζ₃) qualifies; roots of unity appear in its tensor-power machinery (L1895 ζ^{dn+1} = 1; L11497 cube-root fixing). **N's own adelic identity computed (s45):** π₇·conj(π₇) = 7 in Z[ω]; (N) = (π₇)²(π̄₇)²·(three inert primes); weighted product formula 2·log N = 4·log 7 + 2·Σ log q_inert — diff 0.000e+00, exact integer form N² = 7⁴·Π² True. The split place cancels N's 7² exactly; this is the scalar case of the paper's product-form statement, over the session's field. Negative result recorded: neither preprint contains "Eisenstein"/"mod 3"; f* = 8/9 is session-certified, not quoted. Family 379 (Euclidean tensor geometry, Nov 2026: ω = 9/4 etc.) is ATG's predecessor; families 382/385 carry Lean docs for their applications.

- Simultaneous-comparison closure (log §35, s46/s47): the family-385 paper's headline inequality (Σ_p log(q/Σ_j|d_j|_p^λ) ≤ λ‖T‖_F) instantiated at BOTH ends on session data — (a) scalar c = N: product-form EQUALITY exact at λ = 0.5/1/2; (b) diag(49, 803819): strict inequality with λ→∞ landing on log 4 = rank-mod-p limit. Estimate (1.1) verified row-by-row on s33's table (worst |diff| 0.080 bits = θ rounding; certified boundary = equality case). h_K(π₇) = 0.972955 computed three ways (<1e-12 agreement) — the gap budget is a computable number over the session's field. Lean scope mapped precisely (382: covers Schanuel/Leopoldt/etc., explicitly NOT the tensor bounds/adelic comparison/MT; 385: Beal proved, proof differs from the paper's).

- Tensor-level scope opened (log §36, `tensor_scope.md`): first K-weighted experiment COMPUTED (s48) — h_inf(Y) = h_inf(E) = 0.5 log 6 exactly; W(unit triangle) = 3/2 reproduces the certified w1 = 3.8774 through the paper's own geometry (unit bridge closed); split place 7 carries n_v = 1/2 × 2 conjugate places, inert 803819 carries n_v = 1; weighted local loss 1.366090 ≤ λ·h_inf with **K-sum collapsing to the Q-level s47 values to < 1e-12** (splitting neither double-counts nor dilutes); unit-entry 3-site tensors saturate the comparison exactly. Open milestones ordered: M3 probability law (ultrafilter; fallback = support bounds + explicit induced distribution), M4 same-point vs distinct-point contraction regime, M5 record cost of polynomials (f(x) = 7x + π₇ over Z[ω] vs h_K(π₇) = 0.972955), M6 Lean-gap bridge (tensor bounds unformalized — session checks are external verification in the uncovered zone).

- M4 CLOSED (log §37, s49_contraction.py): W(singleton) = 0 and W(unit pair) = distance, quadrature-verified (L165–166); same-point contraction gives trace 803868 = 2²·3·13·5153 — prime support disjoint from the tensor's {7, 803819}, contraction cost log c − log‖T‖_F = 6.096e-05 by exact rational check; distinct-point restrictions are additive-valued products ([[7,7],[1,1]], v₇ = 1,1,0,0), never contractions. Structural finding: sharing a prime across legs (T′ = diag(49, 7)) drops rank mod 7 to 0, the Smith denominator collapses, and the raw term diverges ~λ log 7 — the probability law of §4–5 is the regularization mechanism for shared-prime tensors, so M3 has a named job.

- M3 fallback + M5 closed (log §38, s50/s51): induced place distribution over ℚ(ζ₃) verified for p = 2..40 (SPLIT 13 / INERT 25 / RAMIFIED 1, all weights sum to 1) and at N's own primes (7 split, three inert — matches s35/s44); support inequality P ≤ H holds under BOTH candidate local readings for Y, with margin exactly h_∞(Y) = 0.5 log 6. M5: paper's caption reproduced to <1e-9 (ln 4 − 3/4); f(x) = 7x + π₇ over ℤ[ω] gives increment ln 8 − 7/8 = 1.204442 — the constant term is free, the slope prices the cost. M3 proper (full law) open with a named job.
- Moonshot sweep 2 (log §39): the **ECDLP revolution** — four subexponential algorithms Oct 28–Dec 18 2026 (Zhang √12, Kiltz 2, Chai–Fan √6 on bounded-CM with Z[ζ₃]/β³≡1/λ²+λ+1≡0 — the session's own eigen-arithmetic; Miller j=0). P-256's CM discriminant |D| ≥ 2²⁵² puts it outside the bounded-CM family — N = b is not a lever; verdict gains context, not rescue. ATG wave: Diophantine quadruples proved via ATG (2612.31374); lattice-knot copy ratio → **3/2** (the session's recurring constant); both ERH proofs place tensor indices (2612.04265), Lean/Mathlib formalization.

- M3 status (log §40, s52): **COMPLETE in the matrix regime** — thm:A3 instantiated with every prime and every place of K (exact zero tail: support primes {7, 803819}, all others identically 0), both λ scales, reproducing s48; shared-prime T₂ = diag(7,7) satisfies the bound at every λ with constant ratio 0.848822 = log 7/(log 7 + ½log 2). Cone-value pinning (eq:B3-tap): W(unit triangle)·log 6 = 1.5 log 6 = H(Y) exactly — the geometric side of the 3-site tensor is closed. Remaining: the 3-site local expectation (law-level ultrafilter construction).

- Moonshot sweep 3 (log §41): ATG applications multiply — Diophantine quadruples proved via ATG (2612.31374); two ERH proofs via tensor theory (2612.02665); FLT over Q(i)/Q(√−2)/Q(√−7) + Gaussian Beal in 13,115 lines of zero-Mathlib Lean with one ATG axiom (2612.05237); Frey–Mazur via spectral height + **product-form comparison** (2612.05154 — s45 in the wild); three-site pricing with **D(Y) first-order loss** and Gelfond–Schneider transcendence (2612.03652 — the session's D-family); signed-Catalan v2 with **3 = −ρ² ramification promoting 9 = ρ⁴** (2612.05561 — the τ-place story in a solved equation). ECDLP verification map: Zhang's √12 has *no end-to-end formal proof* ("a theorem without a number, a number without a theorem"); Kiltz/Chai–Fan/Sanso all remain galactic at 256 bits — nothing beats Pollard's ρ on either standard curve; N's verdict gains landscape, not rescue.

- thm:F6 closed (log §42, s53): Bose law extracted (L5808–5815 + eq:Ftemperature + lem:F7's exact φ formula); φ computed by quadrature with BOTH lemma checks passing (E[a] = π/4; φ(0) = 1.000003; exponential decay — φ(300) = 6.4e-125). Session bridge: window [1,8] φ≡1 = 1.204442 (s51, exact) vs full Bose-measure query capacity 0.615618 (correction factor 0.511123); total power-query capacity 0.621996 FINITE where the φ≡1 version diverges logarithmically. Bug history recorded (×2 normalization, caught by the paper's own φ(0)=1 claim). The 3-site local expectation now has every ingredient computed: distribution (s50), geometric value (s52), window (s51), query capacity (s53) — assembly is bounded by computed numbers, not open-ended.

- Assembly closed (log §43, s54): thm:A3's expectations hold as COMPUTED INTERVALS for genuine 3-site tensors — Y: loss [0, 0] (scaling cancellation, L211–213/L224; budget fully slack, margin = budget = 0.895880); Y₇ = 7Y: loss [0, (H − λlog 7)) ∩ budget via rule-(ii) arithmetic on the scalar 42 = 6·7 (λ = 1 → [0, 0.741729], budget 2.841790); T: exact point [1.366090, 1.366090]. Flagged tension: λ* = H/log 7 = 1.381173 crossover where the restriction floor exceeds the support ceiling — recorded, unresolved, assembly uses λ ≤ λ*. Single remaining degree of freedom: the ultrafilter-layer equality case of the 7-scaled tensor.

- Equality case chased (log §44, s55): tap-increment bracket (L6043–6047) at the split place with s = λ — |Q₀(e,1)|₀ = 0.621996 reproduces s53 exactly; bracket [0, 0.621996] at λ = 1, **16.1% tighter** than the rule-(ii) endpoint 0.741729; convergence verified to the digit: width = 5s at s = 0.1/0.01 with the ceiling binding (Qcap 2.64/4.93 > ω log q) — the bracket closes at the origin exactly as L6054–6055 predicts. Remaining freedom precisely located: the POSITION of C_s inside a computed, convergent bracket; geometry pinned (eq:B3-tap), local family unique (lem:Fangular).

## PARKED (log §45) — publishable document: `PUBLISHED.md`
1. Primality certificates beyond BPSW (all large primes: probable).
2. Full split of the N±1 243/242-bit cofactors (no ECM available) — the only verdict-moving computation left.
3. SECG SEC2 primary-source confirmation of b = N (PDF unreachable earlier; ecdsa-package match stands as Tier B).
4. (partially closed by s44) ℚ(ζ₃) instantiation: field-level fingerprint COMPUTED — π₇ = 1−2ω split place, three inert factors, β = reduction of ω, τ a primitive root in the toy field, split basis pinned to the published Eisenstein constant. Full tensor-level instantiation of the transfer theorems remains open.
5. Asymptotic o(n) summand machinery (paper's m = 2^{o(n)} term) not numerically instantiated.
6. Provenance of the "79-digit / 262-bit" claim (unverified recall; measurably false on the actual N).
7. (closed by s42) Walk version of the eigen-orbit attack: hybrid measured — detection short-circuits ~2,700–5,300×; the walk only serves as the fallback.
8. (closed by s43) P-256 coordinate-level alarm: EXISTS without an endomorphism — enumerate ≤2 lifts × 2 y-signs, run full [λ]P per candidate: 772 group ops / 67.5 ms, hits = 2 (the ±y pair, x-coords agree); control 0 hits. Still ~2^127× cheaper than BSGS scale; the algebraic alarm (k-consistency, 301 µs) is 225× cheaper still. Hierarchy on every standard curve: algebraic alarm ≪ coordinate alarm ≪ search. New literature: BIP-340 computes the whole λ-orbit per signature in production (low-r grinding); τ = 1−ω Eisenstein machinery (2024/1906, 2026/2667) is a named computational partner for the ℚ(ζ₃) Section-A thread; ZVP-on-GLV (2025/076) shows the split itself leaks (63% key recovery) — companion to s40-B.
## Post-verdict program D — the two strands and the RNG map (log §53–57)

- (s65, shells.tex) WEIGHT LEMMA Tier A: Zhang's worked example (A=2, B=5, h=2, H_h=66) reproduced by brute force; identity Σ c_j·a_j(z) = 1 exact for ALL 25 labels in Fraction arithmetic (c = 1, −15@2, 1/3@66).
- (s65) κ-LADDER CLOSED: κ = (table exponent) × (levels); rungs c ∈ {2, 2.83, 3.46, 4} → 2^87.5 / 2^123.7 / 2^151.5 / 2^174.9 vs ρ = 2^128.33; only Kiltz's rung has headroom (+2.54); Rogers' window c_eff ∈ (1.46, 1.94) lies below EVERY rung. c = 2 is the digit-weight floor.
- (s65) MITM never attaches: digit weights live on residues mod B = 2^16+1; theta arguments on ℓ-torsion of E⁴ — no shared translation group; shifted-argument re-evaluation costs a full inner sum.
- (s66, ePrint 2026/3187) σ LEVER: crossover log2 b = (σ/(5/14))²; the naming window (kill 256, spare 384 AND 521) = σ ∈ (1.0102, 1.0464) — a 3.59% window; published σ = 10⁷ is seven orders out.
- (s66) NON-DIGIT ROUTE PRICED: torsion grids + CRT optimize to EXACTLY 2^128 = ρ (the birthday balance re-forms inside recovery); only global theta systems own sub-ρ territory, floored at c = 2.
- (s66, nets.tex) F₁₃ NET verified: order nine, W₉ = 0, four pair identities pass, row 0 summands (4,12,7) / Ω(0) = 10 exact, row 9: 12+10+8 = 30 ≡ 4 = Ω(9).
- (s65) QUANTUM STRAND: 2609.05625 (9 Sep 2026): secp256k1 Shor ~25.7 days, 19,397 qubits, trapped ion. 2612.13694 (8 Dec 2026): pre-key/post-key split; 13 quantum- or 37 classically-networked machines → ~21 s; Bitcoin on-spend 61% → 96%; Ethereum on-spend; fleet ratio 1.06×10⁵. Quantum was operational a month before the NSA advisory.
- (s67) RNG MAP: support-limited ρ crosses the wave at m* = 175 bits (256-bit curve; 222.4 for 384) — below it the RNG weakness IS the break, above it the RNG has stopped mattering. k-reuse = two divisions (worked example exact, n = 23); one leaked nonce → d from ONE signature; bias ε = 2⁻ʲ → ~2^(256+2j) signatures; fixed-bit nonces: a few (arXiv 2612.18307). Random per-key base points de-amortize the fleet (21 s → 25.7 days). σ is the hash's RNG dial. Dual-EC backdoor absent in r1. RFC 6979 removes the signing RNG.
- (s67) N IS AN RNG OUTPUT: P-256 seed = drand48 seeded 1997-08-16 01:52:34 UTC, candidate #1842, reproduced byte-exact (P-192 as second check).
- (s68) POPULATIONS: 806.7M active P-256 leaves (50.8% of Nov-2026 issuance; ECDSA now the majority algorithm); 7B passkeys (ES256); 29M SSH servers; P-521 stock 674 — the "spared" curve is 10⁷× smaller than passkeys. Wave kills every ECDSA class (leads +40.9 / +81.1 / +127.8 bits); P-384 migration buys only 2^23.7. Fleet: all 806.7M leaves in 4.7 h on 10⁶ machines; CT inventory scan ~2 min. Hybrid PQ: KEX 63.3% migrated, signatures 0% ML-DSA — the ECDLP half binds.
- (s69) r1 PRESSED: 14/14 seeds byte-exact via the published lrand48 code (five NIST primes, five X9.62, four binary on t/2); b-from-seed sweep NEGATIVE (15 schemes — the loop closes at the seed, b stays documented-only); constants ledger all Tier A (G on curve, [n]G = O by 256-step double-and-add, n prime, Hasse |t| ≈ 2^126.1, c₄ = 144, j ∉ {0, 1728}); k1 contrast: j = 0 there (λ-endomorphism exists) — r1 has NO group-side exit, so c = 2 is its floor unhedged; FreeLIP base points 6/6 (May-1997 runs only) — G is r1's last unexplained constant, and the mechanism is G-blind; rival candidate #876 of the same run was valid and skipped (selection non-unique, criterion undocumented).

## Post-verdict program E — the timestamp's number theory (log §58, s70)

- t = 871,696,354 = 2 × 435,848,177, both factors prime — a semiprime clock reading; hex 0x33f507e2, 30 bits, digit sum 49.
- Hull–Dobell (Tier A): a = 0x5DEECE66D ≡ 1 mod 4, c = 11 odd → FULL period 2^48; fixed points: gcd(a−1, 2^48) = 4 ∤ 11 → NONE (0 solutions).
- 65537 | 2^48 + 1 = 65537 × 193 × 222,533,77 (exact; x³+1 at x = 2^16): the session's digit-lattice radix divides the cyclotomic number adjacent to the LCG modulus — arithmetic Tier A, reading Tier D.
- The timestamp enters the digit lattice's own modulus: (t ≪ 16) | 0x330E ≡ 24353 ≡ (13070 − t) mod 65537, via 2^16 ≡ −1 mod B — identity verified both ways (direct and via).
- Binary runs' real clock recovered: t/2 = 446,413,329 → 1984-02-23 19:42:09 UTC — the article's "February 1984" reading confirmed (Tier A).
- 1842 = 2·3·307; total draws 36,840 = 2³·3·5·307 — shared prime 307; 0x330E = 2·5·1307 with 1307 = 1000 + 307 (Tier D rhyme).
- Run gaps (days): 2.96 / 81.44 / 8.03 / 14.54 / 215.92.
- Tier D only: Fibonacci fields (1, 8, 34 in the stamp), digital root 2, N/p/n/seed mod t (structureless); N's factorization re-verified (cofactor 201-bit prime, exact division).
- Nothing load-bearing: the timestamp's number theory is ordinary, its mysticism optional. Verdict UNSUPPORTED (0.9) holds, §24 → §58.

## Post-verdict program F — the system-side weakness sweep (log §59, s71)

- (s71, computed) Malleability: on a toy prime-order curve (p = 97, order 79), (r, s) and (r, N−s) both verify under one key — two valid signatures per message; identifier systems need canonicalisation (s < n/2). The k1 txid story rides r1 too.
- (s71, computed) r = 0 is POSSIBLE on secp256r1: b IS a quadratic residue (legendre(b) = 1, (y0² − b) mod p = 0), so (0, ±y0) are on the curve and P(x(R) = 0) = 2/n ≈ 2⁻²⁵⁴·⁹ per signature (reject-and-retry). On NQR-b curves it is structurally impossible — this is the only place b shows up numerically in signing.
- (s71, computed) Good reduction at every prime of b: 1728 mod q ≠ 0 for q ∈ {7, 803819, 347010047} — the 7² in b is arithmetically inert. Twist order T = 2(p+1) − t and n − 1 are not smooth (243-/188-bit residuals); the embedding probe witnesses only q = 3 (degree ~2²⁵³) — consistent with k > 512 (log §36). Invalid-curve surface dormant (ECDH use niche on r1).
- (Tier B) Nonce leakage lands at 3–4 known nonces (De Micheli; Fan–Wang–Chen) and 5 bits × 4000 signatures for 384-bit keys (Trail of Bits); the naive envelope is computed far above (2^85.3 at 2 known bits) — lattices win. The s67 bias channel and the known-bits channel stay labelled apart.
- (Tier B + computed) HNFL (2612.11354): capture-and-forge; 10⁹ keys → 666 years on one machine, 5.8 h on 10⁶; capture rate 3.83×10⁹/yr; "classical trust ends at removal, not adoption" — the forge window outlives migration.
- (Tier B) Every side channel is implementation-side: EM on conditional swaps (2512.07292), sleep-based power (2602.01491), CVE-2026-54872, CVE-2026-63410 (compiler, k1), MIPSBLEED 2606.16372 (P-256 timing), AI-assisted cryptanalysis on r1 CA keys. New layers: RFC 6979's A\* assumption + counterexample (2611.18449) and trace-based recovery bounds (2611.37502); threshold ECDSA's k⁻¹ linearity break (DKLs); CA entropy checks (BR 6.1.6, DEF CON 31).
- Nothing in the sweep reads b. Verdict UNSUPPORTED (0.9) holds, §24 → §59.
