# GitHub companion post — standalone explainer (assumes no prior thread)

## Long form (premium post)

**Was a magic number built into the curve everyone uses?**
https://github.com/thetacoin/p256-b-forensics

The claim: N = 41058363725152142129326129780047268409114441015993725554835256314039467401291 was "engineered so ECDSA curves are easy to crack." The audit: 59 sections of forensics, 82 scripts, every number computed in-session, nothing recalled. Verdict: **UNSUPPORTED, confidence 0.9.**

First problem — the claim's own description fails. N is 77 digits / 255 bits, not "79 digits / ~262 bits." And it is not an order or a modulus: it is the b-coefficient of NIST P-256 (secp256r1), verbatim, hex-for-hex in the standard — the curve behind 806.7M live web certificates, 7B passkeys, and most SSH host keys. P-256's actual group order is a *different* 256-bit prime. That mismatch turns out to be the whole ballgame.

What was measured:
- **Factorization:** N = 7² · 803819 · 347010047 · P₂₀₁ — composite, but cryptographically inert. N never appears as a group order, so Pohlig–Hellman has nothing to bite.
- **Structural battery:** prime order, h = 1, k = 1, no Heegner CM, embedding degree > 512. Generic DLP ≈ 2¹²⁸. No anomaly, no supersingularity, no small subgroup.
- **Null model (200 random samples):** smallest prime factor at the 10.7th percentile; N±1 smoothness at the 24.5th / 31st. Unremarkable is a result, not a dead end.
- **Cost, both sides:** the 2.01× corner exists only when the GLV split is GIVEN or the RNG is broken; a random-nonce attacker pays a measured 25–40% tax and plateaus at ~1.3–1.7×.
- **Provenance, replayed:** the curve was drawn by lrand48 seeded by a 1997 wall clock (1997-08-16 01:52:34 UTC), candidate #1842 — byte-exact, 14/14 across all NIST/X9.62/binary families, with the binary runs' real clock recovering to Feb 1984. A rival candidate (#876) was valid and skipped; the b-from-seed sweep is negative across 15 schemes. The boring explanation survives every test.

What survived as real: N's factorization wears a genuine **Eisenstein fingerprint**. Over K = ℚ(ζ₃): 7 SPLITS (π₇ = 1−2ω), the other three factors INERT — and the product formula computes exactly (diff 0.000e+00; N² = 7⁴·Π²). The split basis reproduces libsecp256k1's published Eisenstein constant exactly. It lands, end to end, inside December 2026's arithmetic-tensor program. That is the shareable version: not "engineered to be weak," but a standard constant with excellent arithmetic neighbors.

The repo also sweeps the systems that ride the curve: signature malleability, computed ((r, s) and (r, N−s) both verify under one key); **r = 0 is actually possible on P-256** because b is a quadratic residue — the only place the choice of b shows up numerically in signing at all; nonce leakage cracks keys in 3–4 signatures; harvest-now-forge-later puts 10⁹ keys at 666 years on one machine or 5.8 hours on 10⁶. And every 2025–26 side-channel attack reads the implementation, not the coefficient: EM, sleep-based power, timing CVEs (one of them: a compiler leaked the key), microarchitectural probes. The weak points live in code, compilers, power, caches, and the calendar.

Inside: the published adjudication, the full ledger with programs A–F, the session log §1–59, 82 reproducible scripts, 90 captured outputs, and the local paper sources. Tagged v1.0 with a permalink for citing.

*"Engineered for easy curves": no. "Engineered for something": a standard constant, born from a 1997 wall clock.*

## Short teaser (≤280 chars)

N = 41058…401291, claimed "engineered so ECDSA is easy to crack." It's P-256's b-coefficient: composite, inert, k > 512, and its origin replays byte-exact from a 1997 wall clock. 59 sections, 82 scripts, verdict UNSUPPORTED (0.9). Full ledger: https://github.com/thetacoin/p256-b-forensics