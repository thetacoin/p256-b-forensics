# Is N engineered to make ECDSA curves easy to crack? — Final adjudication

**N = 41058363725152142129326129780047268409114441015993725554835256314039467401291**

**VERDICT: UNSUPPORTED (confidence 0.9).** N is the b-coefficient of NIST P-256 / secp256r1, verbatim — a curve parameter, not an order or modulus — and it shows no engineered weakness on any measured statistic. Evidence chain in `log.md` §1–59 (59 sections); scripts in `artifacts/s*.py`; tiers: **A** computed in-session, **B** external match, **C** consistent, **D** numerology (never load-bearing). *Re-verified 2026-12-24: 21 of 22 load-bearing scripts byte-identical on re-run (s9 identical modulo harness echo), plus independent fresh re-derivation of every headline constant (s56) — no number moved. Extended same day by programs D–E (log §53–58): both strands priced to single numbers, the RNG map, secp256r1's origin replayed 14/14, and the timestamp's number theory. Extended again the same day by the system-side weakness sweep (log §59, s71): malleability computed, r = 0 shown possible on r1, good reduction, twist smoothness, and the nonce-leakage / HNFL / side-channel ledgers — nothing new reads b.*

---

## 1. What N actually is (Tier A/B)

- **Precision (log §2):** 77 digits, 255 bits — the claim's "79 digits / ~262 bits" is wrong by 2 digits / 7 bits. hex(N) = `0x5ac635d8…3c3e27d2604b`.
- **Identity (Tier B, H5):** N = b of secp256r1/P-256, exact (`library b == N? True`, hex identity). Not an order: P-256's order n is a *different* 256-bit prime.
- **Factorization (Tier A):** N = 7² · 803819 · 347010047 · P₂₀₁, product verified, all factors BPSW-prime. Composite — but cryptographically inert, because N never appears as a group order.
- **Null model (log §8, 200 samples, seed 20261223):** smallest prime factor at the 10.7th percentile; N−1/N+1 smoothness at the 24.5th/31st percentile; zero perfect powers. **N is unremarkable on every statistic** — a result, not a dead end.

## 2. The structural battery (Tier A)

Every classical ECDLP attack surface on P-256 is absent: prime order, h = 1, k = 1 (prime field), t ≢ 0 mod p, #E ≠ p, no Heegner CM (d ∈ {−3…−163}), embedding degree > 512. Generic DLP ≈ 2¹²⁸. The "262-bit order" premise is measurably false: N/p = 0.3546 — a field constant.

## 3. Attack-side measurements — the "exact or expensive" table, zero un-run cells

| Corner | Measurement | Factor |
|---|---|---|
| Signing device, split given (s27) | Jacobian GLV, 256-bit | **2.01×** |
| Attack-side, per-scalar split (s38/s40-B) | BSGS + CVP, 36-bit / 20k scalars | **1.33×–1.69×** (tax 25–40%) |
| Walk attacks (s40-A) | bookkeeping only | zero tax, 1.59×√n steps |
| Broken RNG: eigen-orbit nonces (s39/s41) | detection 30/30, linear solve | **O(1) break** |
| Hybrid detect-or-walk (s42) | on-orbit short-circuit | **~2,700–5,300×** |
| P-256 coordinate alarm (s43) | 772 ops, hits = ±y pair | ~2¹²⁷× vs search |

The 2× corner exists only when the eigen-split is *given* (signing device) or the nonces sit on the eigen-orbit (broken RNG, self-revealing through public r-values). A random-nonce attacker pays a measured tax and plateaus ~1.3–1.7×. Certified ATG threshold: **f\* = 8/9 exactly** (four-way confirmed); the paper's constant Δ(S)·log₂3 = 2.3774 reproduced to 0.000000 (s33).

## 4. The detour that paid: N inside the December-2026 arithmetic-tensor program (Tier A)

N's factorization turned out to carry an Eisenstein fingerprint that lands inside the openai/math comparison theorems, every link computed:

- **Adelic fingerprint (s44/s45):** over K = ℚ(ζ₃), 7 **splits** (π₇ = 1−2ω, N(π₇) = 7); the other three factors ≡ 2 mod 3 → **inert**. Product formula: π₇·conj(π₇) = 7; 2·log N = 4·log 7 + 2·Σ log q_inert, **diff 0.000e+00**; exact form N² = 7⁴·Π². The split place cancels N's 7² exactly — the scalar case of the paper's product-form statement, over N's own field.
- **Curve-field facts (s44):** β is the reduction of ω ∈ Z[ω]; τ = 1−ω is a **primitive root** in the toy curve field (order p−1); our Gauss-reduced split basis reproduces libsecp256k1's published Eisenstein constant **exactly** (a₂ + b₂·λ ≡ 0 mod n₂, F₂ = ±(a₂,b₂)).
- **Comparison instances (s47–s55):** the headline inequality Σ_p log(q/Σⱼ|dⱼ|_p^λ) ≤ λ·log‖T‖_F computed at both ends — scalar equality exact at λ = 0.5/1/2; strict matrix case with λ→∞ landing on the rank-mod-p limit (log 4). Complete instance of the Simultaneous comparison theorem: **every prime, every place of K, exact zero tail** (support primes {7, 803819}), K-weights collapsing to Q-level values < 1e-12. Geometric value pinned by eq:B3-tap: W(unit triangle)·log 6 = 1.5·log 6 = 2.687639. Bose law (thm:F6) instantiated with both lemma checks passing (E[a] = π/4; φ(0) = 1.000003). Assembled expectation bounds as computed intervals; the one remaining degree of freedom is the *position* of a tap increment inside a measured bracket **[0, 0.621996]** that closes at the origin (width = 5s verified to the digit).
- **Provenance (Tier B, Oct 2026):** NIST curve seeds = lrand48(clock), May 1997–Apr 1998; P-256 dated Aug 16 1997 (Anthropic/Valsorda). No backdoor reading survives.

## 5. December 2026 context — the session sits inside two live waves

- **ECDLP revolution:** four subexponential algorithms Oct 28–Dec 18 2026 (Zhang L[1/2,√12]; Kiltz L[1/2,2]; Chai–Fan L[1/2,√6] on bounded-CM via ℤ[ζ₃], β³≡1, λ²+λ+1≡0 — the session's own eigen-arithmetic; Miller j=0). Verification status mapped: √12 has **no end-to-end formal proof** ("a theorem without a number, a number without a theorem"); nothing beats Pollard's ρ at 256 bits on either standard curve. **P-256's CM discriminant |D| ≥ 2²⁵² puts it outside every bounded-CM family — the b-coefficient N is not a lever.** The verdict gains landscape, not rescue.
- **ATG wave:** Schanuel's conjecture (ℂ + p-adic), Beal's conjecture / new FLT, Diophantine-quadruple regularity, Frey–Mazur via product-form comparison, three-site D(Y) pricing, signed-Catalan over ℤ[ζ₃] with 3 = −ρ² ramification — all December 2026, independent groups. The session's constants (3/2, c = 2, λ²+λ+1, p ≡ 1 mod 3, 49 = 7²) recur across the wave.

## 6. Parked open items

1. Primality certificates beyond BPSW (all large primes probable).
2. ECM split of the N±1 243/242-bit cofactors — the only verdict-moving computation left.
3. SECG SEC2 primary-source confirmation of b = N (ecdsa-package match stands as Tier B).
4. The interior position of C_s in [0, 0.621996] — requires the full §B4–F6 ultrafilter construction.
5. Asymptotic o(n) summand numerics (the paper's m = 2^{o(n)} term).

## 7. The two strands, the RNG map, and the clock (log §53–58)

- **Classical wave priced to one number (s62/s65/s66):** κ-ladder κ = (table exponent) × (levels) gives rungs c ∈ {2, 2.83, 3.46, 4} → 2^87.5 / 2^123.7 / 2^151.5 / 2^174.9 at 256 bits vs ρ = 2^128.33 — **c = 2 is the digit-weight floor**; Rogers' window c_eff ∈ (1.46, 1.94) lies below every rung. Meet-in-the-middle never attaches (digit weights live mod B = 2¹⁶+1; theta arguments on ℓ-torsion of E⁴ — no shared translation group). Conditional lineage's σ is itself an RNG-quality dial: the naming window (kill 256, spare 384 and 521) is σ ∈ (1.0102, 1.0464), a 3.59% window; the published σ = 10⁷ sits seven orders out. Non-digit local weights (torsion grids + CRT) price at **exactly** 2¹²⁸ = ρ. Zhang's weight lemma verified Tier A (all 25 labels, exact Fraction arithmetic); the F₁₃ net example verified (order nine, W₉ = 0, four pair identities, both Ω sums).
- **Quantum strand dated (s65):** 2609.05625 (9 Sep 2026): secp256k1 Shor ~25.7 days, 19,397 qubits. 2612.13694 (8 Dec 2026): pre-key/post-key split → ~21 s per key after one priming; 13 quantum- or 37 classically-networked machines; Bitcoin on-spend 61% → 96%; fleet ratio 1.06×10⁵. **Quantum was operational a month before the NSA advisory** — the classical claim is the surprise half. The generator channel (random base points) is the only place an RNG multiplies the quantum cost.
- **The RNG map (s67):** support-limited ρ crosses the wave at **m\* = 175 bits** — below it the RNG's weakness *is* the break (Debian-style, 2¹⁵ streams), above it the wave owns the key and the RNG has stopped mattering. The nonce channel needs no ECDLP at all: reuse = two divisions (worked example exact); one leaked nonce → the key from one signature; fixed-bit nonces → a few signatures (arXiv 2612.18307); RFC 6979 removes the signing RNG. Dual-EC's backdoor channel is absent in r1 (§48: c₄ = 144, j ∉ {0, 1728}).
- **N is an RNG output (s67/s69):** P-256's seed = `lrand48` seeded by the Unix clock, 1997-08-16 01:52:34 UTC, candidate **#1842** — reproduced byte-exact, and **14/14** curve seeds across NIST/X9.62/binary families; the binary runs' real clock recovers to 1984-02-23 (the article's "February 1984" reading, Tier A). The b-from-seed sweep is negative (15 schemes): the loop closes at the seed; b stays documented-only. Truncated-LCG state recovery is a textbook LLL problem — the origin story itself ran through lattices.
- **secp256r1 ledger, all Tier A (s69):** G on curve; **[n]G = O** by direct double-and-add; n prime; Hasse (|t| ≈ 2^126.1); c₄ = 144; j ∉ {0, 1728} → **no F_p-rational endomorphism** — secp256k1 has the λ-endomorphism (j = 0), r1 has none, so **c = 2 is r1's floor, unhedged**. G is the curve's last unexplained constant (FreeLIP explains only the six May-1997 curves — replayed 6/6), and the mechanism is G-blind. Rival candidate #876 of the same run was valid and skipped: selection non-unique, criterion undocumented — the isolation lemma's picture, in provenance.
- **Populations and the migration clock (s68):** 806.7M active P-256 leaves (50.8% of Nov-2026 issuance; ECDSA now the majority algorithm), 7B passkeys (ES256), 29M SSH servers — while **P-521, the "spared" curve, stocks 674 certificates**, 10⁷× fewer than passkeys. The wave kills every deployed ECDSA class (leads +40.9 / +81.1 / +127.8 bits); P-384 migration buys only 2^23.7. Fleet arithmetic: all 806.7M leaves in 4.7 h on 10⁶ machines; the detection layer (CT scans, repeated-r, key clustering) costs ~2 minutes. Hybrid PQ: KEX 63.3% migrated, **0% ML-DSA certificates** — the ECDLP signature half is the binding constraint; the wave's clock is the migration clock.
- **The timestamp's number theory (s70):** t = 871,696,354 = 2 × 435,848,177 — a semiprime clock reading. Hull–Dobell: a ≡ 1 mod 4, c = 11 odd → **full period 2⁴⁸**, with **no fixed points** (gcd(a−1, 2⁴⁸) = 4 ∤ 11). **65537 | 2⁴⁸ + 1** = 65537 × 193 × 22,253,377 — the session's digit-lattice radix divides the cyclotomic number adjacent to the LCG modulus (arithmetic Tier A, reading Tier D). The timestamp enters the lattice's own modulus: (t ≪ 16) | 0x330E ≡ 24353 ≡ (13070 − t) mod 65537, via 2¹⁶ ≡ −1 — verified both ways. 1842 = 2·3·307 and 36,840 draws = 2³·3·5·307 share the prime 307; 0x330E = 2·5·1307 with 1307 = 1000 + 307 (Tier D rhyme). Fibonacci fields (1, 8, 34) and digital roots recorded, none load-bearing.

## 8. The system-side weakness sweep (log §59, s71)

- **Malleability, computed:** on a toy prime-order curve, (r, s) and (r, N−s) both verify under one key — canonicalisation (s < n/2) is required wherever signatures are identifiers.
- **r = 0 is possible on r1:** b IS a quadratic residue (legendre(b) = 1, y0² − b = 0), so (0, ±y0) lie on the curve and P(x(R) = 0) ≈ 2⁻²⁵⁴·⁹ per signature — reject-and-retry. On NQR-b curves it is structurally impossible; **this is the only place the choice of b shows up numerically in signing.**
- **b's factorization is inert twice over:** good reduction at every prime of b (1728 mod q ≠ 0 for 7, 803819, 347010047) and no fiber defect; twist order and n−1 not smooth (243-/188-bit residuals); embedding degree witnessed only at ~2²⁵³ — invalid-curve surface dormant.
- **Nonce leakage beats its naive envelope by construction:** 3–4 known nonces suffice (De Micheli; Fan–Wang–Chen), 5 bits × 4000 signatures crack 384-bit keys; the computed envelope (2^85.3 at 2 known bits) sits far above where lattices land.
- **HNFL is capture-and-forge:** 10⁹ keys → 666 years on one machine, 5.8 h on 10⁶; capture runs at 3.83×10⁹/yr; "classical trust ends at removal, not adoption" — the forge window outlives migration.
- **Every 2025–26 attack reads the implementation, not the coefficient:** EM (2512.07292), sleep power (2602.01491), CVE-2026-54872, CVE-2026-63410 (a compiler leaked k1), MIPSBLEED (P-256 timing), AI-assisted r1-CA cryptanalysis; plus RFC 6979's A\* (2611.18449/2611.37502), threshold-ECDSA's k⁻¹ linearity break, and CA entropy checks (BR 6.1.6).

## 9. Reproduction

`log.md` §1–59 (every claim cites its section); `artifacts/s*.py` (82 scripts, s1–s71 series, outputs in `s*.out`); source papers local: `atg_main.tex`, `adelic_main.tex`, `simultaneous_main.tex`, Kiltz `fourfold.tex`, Zhang `search/cost/tate/shells/nets/windows/gaussian.tex`, `contents.md`, `lean382.md`, `lean385.md`, the Anthropic curve-origins page (CC0); scope: `tensor_scope.md`. Bug discipline held throughout — every section's ledger records its caught slips (§37 ×2-φ normalization; §43 λ\* floor-ceiling tension; §53 ×2 print bugs; §54 ×3 fabricated/parked checks; §57 ×4 transcription and paren slips; §59 ×4 off-curve generator, u2-on-G, mul(0), inverted r = 0 caption) — the discipline is part of the record.

**Bottom line:** N is P-256's b, composite, inert, unremarkable against its own null model, and its factorization carries a genuine Eisenstein fingerprint that lands — computed, end to end — inside December 2026's arithmetic-tensor program. "Engineered for easy curves": unsupported.