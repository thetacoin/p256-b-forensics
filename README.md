# Is N engineered to make ECDSA curves easy to crack?

**N = 41058363725152142129326129780047268409114441015993725554835256314039467401291** — the b-coefficient of NIST P-256 / secp256r1, verbatim.

**VERDICT: UNSUPPORTED (confidence 0.9).** N is a curve parameter, not an order or modulus, and it shows no engineered weakness on any measured statistic: prime-order curve, h = 1, k = 1, no Heegner CM, embedding degree > 512, unremarkable against a 200-sample null model — while its factorization (7² · 803819 · 347010047 · P₂₀₁) carries a genuine Eisenstein fingerprint that lands, computed end to end, inside December 2026's arithmetic-tensor program. The origin chain replays byte-exact from a 1997 wall clock (lrand48, candidate #1842, 14/14 across families). Evidence: 59 log sections, programs A–F, 82 scripts.

## What's in here

- `writeup/PUBLISHED.md` — the published adjudication (sections 1–9)
- `writeup/report.md` — the full ledger with programs A–F
- `writeup/x_thread.md` — the 25-post X thread (v4)
- `log/log.md` — session log §1–59; every numeric claim cites its section
- `artifacts/scripts/` — 82 Python scripts, s1–s71 series (sympy + stdlib only; no sage/pari)
- `artifacts/outputs/` — captured run outputs (90 files: `*.out`, `*.txt`)
- `artifacts/sources/` — local paper sources: `atg_main.tex`, `adelic_main.tex`, `simultaneous_main.tex`, `kiltz_fourfold.tex`; catalogs and scope notes (`contents.md`, `tensor_scope.md`, `lean382.md`, `lean385.md`); web captures (`ecdsa_wiki_capture.md`, `s59_section.md`)
- Note: Zhang's six papers (`search/cost/tate/shells/nets/windows/gaussian.tex`) are cited in the log by section but not bundled — fetch from ePrint on demand.

## Tiers and discipline

- **A** computed in-session · **B** external match · **C** consistent · **D** numerology (never load-bearing)
- Null model mandatory; computed preferred over recalled; unverified recall marked UNVERIFIED
- Bug ledger per section: §37 ×2, §43 ×1, §53 ×2, §54 ×3, §57 ×4, §59 ×4 — every slip caught before logging

## Reproduction

Run any script directly: `python artifacts/scripts/sNN_name.py` — each prints its own ledger; the log sections quote the commands and the captured outputs. Headline constants (N's factorization, `[n]G = O`, the 14/14 seed replays, the κ-ladder rungs, the 65537 divisibility) all re-derive in seconds.