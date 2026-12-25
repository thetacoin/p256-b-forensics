# Is N engineered to make ECDSA curves easy to crack?

**N = 41058363725152142129326129780047268409114441015993725554835256314039467401291**

The claim: this number was engineered so that ECDSA curves built on it are easy to crack.
The program: 59 sections of forensic adjudication, 82 scripts, every numeric claim computed in-session and cited to its log section.

## The verdict

> **UNSUPPORTED — confidence 0.9.**

N is the **b-coefficient of NIST P-256 / secp256r1, verbatim** — a curve parameter, not an order or a modulus. The claim's own description fails on contact: N is 77 digits / 255 bits, not "79 digits / ~262 bits," and P-256's actual group order `n` is a *different* 256-bit prime. N is composite (7² · 803819 · 347010047 · P₂₀₁, all factors prime) but cryptographically inert — it never appears as a group order, so Pohlig–Hellman has nothing to bite. On every measured statistic N is unremarkable against its own 200-sample null model. And the boring explanation survives every test: the curve was drawn by `lrand48` seeded by a 1997 wall clock.

## What was measured

**The structural battery (all present-and-absent checks):** prime order, h = 1, k = 1 (prime field), t ≢ 0 mod p, #E ≠ p, no Heegner CM (d ∈ {−3…−163}), embedding degree > 512. Generic DLP ≈ 2¹²⁸. No anomaly, no supersingularity, no small subgroup.

**The null model (mandatory):** 200 random 77-digit samples — smallest prime factor at the 10.7th percentile, N±1 smoothness at the 24.5th / 31st, zero perfect powers. Unremarkable is a result, not a dead end.

**The "exact or expensive" table (both sides measured):** signing device given the GLV split 2.01×; attack-side per-scalar split 1.33–1.69× (a measured 25–40% CVP tax); walk attacks zero tax at 1.59×√n; broken-RNG eigen-orbit nonces O(1); hybrid detect-or-walk ~2,700–5,300×. The cheap corners exist only when the split is *given* or the RNG is *broken*. Random nonces plateau at ~1.3–1.7×.

**The detour that paid:** N's factorization carries an Eisenstein fingerprint. Over K = ℚ(ζ₃): 7 SPLITS (π₇ = 1−2ω, N(π₇) = 7), the other three factors INERT (≡ 2 mod 3). The product formula computes exactly — 2·log N = 4·log 7 + 2·Σ log q_inert, diff 0.000e+00; N² = 7⁴·Π². The split place cancels N's own 7² precisely. The split basis reproduces libsecp256k1's published Eisenstein constant exactly. This lands, end to end, inside December 2026's arithmetic-tensor program.

**The December 2026 landscape:** four subexponential ECDLP algorithms in eight weeks (Zhang, Kiltz, Chai–Fan, Miller) — but nothing beats Pollard's ρ at 256 bits on either standard curve, and P-256's CM discriminant |D| ≥ 2²⁵² sits outside every bounded-CM family. The b-coefficient is not a lever. Quantum, dated: ~25.7 days / 19,397 qubits (Sep 9) → ~21 s per key fleet-wide after one priming (Dec 8); the fleet of 806.7M active P-256 leaf certificates cracks in 4.7 hours on 10⁶ machines — while P-521, the "spared" curve, stocks 674 certificates.

**The provenance replay:** P-256's seed = `lrand48` seeded 1997-08-16 01:52:34 UTC, candidate **#1842**, byte-exact — and 14/14 across all NIST / X9.62 / binary families, with the binary runs' real clock recovering to 1984-02-23. Rival candidate #876 was valid and skipped; the b-from-seed sweep is negative across 15 schemes. The loop closes at the seed; b stays documented-only.

**The system-side sweep:** malleability computed ((r, s) and (r, N−s) both verify); **r = 0 IS possible on P-256** because b is a quadratic residue — the only place the choice of b shows up numerically in signing at all; good reduction at every prime of b; twist and n−1 not smooth; nonce leakage in 3–4 signatures; harvest-now-forge-later at 666 years on one machine / 5.8 h on 10⁶; every 2025–26 side-channel attack reads the implementation, not the coefficient.

## What's in here

| Path | Contents |
|---|---|
| `writeup/PUBLISHED.md` | the published adjudication (sections 1–9) |
| `writeup/report.md` | the full ledger, programs A–F |
| `writeup/x_thread.md` | the 25-post X thread (v4) |
| `writeup/github_companion.md` | standalone GitHub companion post + short teaser |
| `log/log.md` | session log §1–59 — every claim cites its section |
| `artifacts/scripts/` | 82 Python scripts, s1–s71 (sympy + stdlib only; no sage/pari) |
| `artifacts/outputs/` | 90 captured run outputs |
| `artifacts/sources/` | local papers: `atg_main.tex`, `adelic_main.tex`, `simultaneous_main.tex`, `kiltz_fourfold.tex`; catalogs and web captures |

Zhang's six papers (`search/cost/tate/shells/nets/windows/gaussian.tex`) are cited in the log by section but not bundled — fetch from ePrint on demand.

## Tiers and discipline

- **A** computed in-session · **B** external match · **C** consistent · **D** numerology (never load-bearing)
- Null model mandatory; computed preferred over recalled; unverified recall marked UNVERIFIED
- Bug ledger per section — §37 ×2, §43 ×1, §53 ×2, §54 ×3, §57 ×4, §59 ×4 — every slip caught before logging

## Reproduction

Run any script directly: `python artifacts/scripts/sNN_name.py` — each prints its own ledger; the log quotes the commands and captured outputs. The headline constants (N's factorization, `[n]G = O`, the 14/14 seed replays, the κ-ladder rungs, the 65537 divisibility) all re-derive in seconds.

**Cite this snapshot:** [release v1.0](https://github.com/thetacoin/p256-b-forensics/releases/tag/v1.0) · [frozen tree](https://github.com/thetacoin/p256-b-forensics/tree/v1.0)

---

*"Engineered for easy curves": no. "Engineered for something": a standard constant with good arithmetic neighbors, born from a 1997 wall clock.*