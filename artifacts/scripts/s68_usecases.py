# s68: who rides N, and what adjacent tech exploits it in tandem
import math

LN2 = math.log(2)
def wave(bits, c):           # same L[1/2,c] leading term as s62/s65
    lb = bits * LN2
    return c * math.sqrt(lb) * math.sqrt(math.log(lb)) / LN2
def rho(bits):               # Pollard rho, same constant as s56: bits/2 + log2(sqrt(pi/2)) = +0.33
    return bits / 2 + math.log2(math.sqrt(math.pi / 2))

# ---------- 1. The N population (Tier B anchors, arithmetic checked) ----------
print("(1) WHO RIDES N -- populations, Dec 2026 anchors")
p256_active = 806.7e6        # ctlogs.dev populations, 2026-12-24: ECDSA P-256 leaves
p384_active = 210.9e6
p521_active = 674
passkeys    = 7.0e9          # FIDO Alliance, Oct 2026 (ES256 = P-256 signature scheme)
ssh_hosts   = 29e6           # Diwen Xue / Censys, 22 Nov 2026
print(f"    web PKI active leaves:  P-256 {p256_active:.1e}   P-384 {p384_active:.1e}   P-521 {p521_active}")
print(f"    passkeys (ES256):       {passkeys:.1e}")
print(f"    SSH servers:            {ssh_hosts:.1e}")
print(f"    new certs Nov 2026:     P-256 319.5M/mo (50.8% of 629.3M);  P-521: 143/mo")
print(f"    P-521 stock/new ratio:  {passkeys / p521_active:.1e}x -- the naming pattern's 'spared'")
print("    curve guards a population ~10 million times smaller than passkeys.")
print("    Carrier-only family (secp256k1, different b, same 256-bit group): Bitcoin,")
print("    Ethereum/EVM (ecrecover precompile), Lightning -- the wave reaches both, b-blind.")

# ---------- 2. Cost by deployed key class: the wave kills every ECDSA class ----------
print()
print("(2) per-class ledger (idealized leading terms)")
for bits in (256, 384, 521):
    w = wave(bits, 2.0)
    r = rho(bits)
    print(f"    P-{bits}: wave(c=2) 2^{w:.1f}  vs rho 2^{r:.2f}  -> wave lead {r - w:+.1f} bits"
          f"   [{'wave wins' if w < r else 'rho wins'}]")
print("    P-384 migration (Let's Encrypt default, 'stronger' per Mozilla) moves the wave")
print("    from 2^87.5 to 2^111.2 -- buys 2^23.7 bits; rho moves +2^64. The lead GROWS with")
print("    size: the wave kills every deployed ECDSA class at leading term. Only ML-DSA")
print("    escapes -- and 0 of 8,224 top sites carry one (Stingrai census, Dec 2026).")

# ---------- 3. Quantum fleet economics over the N population ----------
print()
print("(3) fleet fit: 21 s post-key per key after one priming (2612.13694)")
k = p256_active
for F in (1, 100, 10_000, 1_000_000):
    t = 21 * math.ceil(k / F)
    days = t / 86400
    tag = f"{days:.1f} days" if days < 400 else f"{days / 365:.1f} years"
    print(f"    F = {F:>9,} machines -> {tag:>12}   for ALL {k:.2e} active P-256 leaves")
print(f"    retry economics: on-spend success ~96% -> expected attempts 1/0.96 = {1 / 0.96:.3f} (+4.2%)")
print("    static server keys are the IDEAL fleet workload: pre-key once, post-key per key.")
print("    CA intermediates (few keys, huge signing volume -- DNSSEC-style) amortize hardest.")

# ---------- 4. Detection layer: adjacent tech is nearly free next to the crack ----------
print()
print("(4) detection workload (the tandem layer costs nothing next to 2^87.5)")
for rate, tag in ((1e9, "1e9 certs/s (optimistic)"), (1e7, "1e7 certs/s (real infra)")):
    print(f"    full CT inventory scan, {tag}: {p256_active + p384_active:.2e} certs -> "
          f"{(p256_active + p384_active) / rate / 60:.1f} min, ONE pass")
q = 1e9
coll = q * q / 2 / 2**256
print(f"    accidental repeated-r in {q:.0e} signatures: {coll:.2e} = 2^{math.log2(coll):.1f}"
      "  -> every observed reuse is an RNG failure, never chance")
print("    repeated-r scan, key clustering by public key, repeated-signature detection:")
print("    all O(N) hashing -- minutes of CPU against an exponent of 87.")

# ---------- 5. The support axis line across deployments ----------
print()
print("(5) which deployments sit below m* = 175 (s67)?")
print("    mainstream N populations (CSPRNG-seeded certs, platform passkeys, HSM/TPM):")
print("    all full-entropy -> WAVE/QUANTUM axis; the RNG has stopped mattering.")
print("    historical weak ceremonies (Debian 2^15 streams): support axis, 2^15 brute force.")
print("    deterministic signing (RFC 6979): signing RNG gone; identical (key, message) ->")
print("    identical signature bytes -> cross-service correlation is structural, not ECDLP.")

# ---------- 6. Hybrid PQ: the ECDLP half is the binding constraint ----------
print()
print("(6) tandem with hybrid post-quantum TLS:")
print("    KEX migrated: 63.3% of top-10k negotiate X25519MLKEM768 (Stingrai, Dec 2026).")
print("    Signatures NOT migrated: 0% ML-DSA certificates; 55% RSA-2048 / 40% P-256.")
print("    -> the certificate signature half is the last classical 256-bit object;")
print("       the wave's clock IS the migration clock. Ecosystem already re-routing: Mozilla")
print("       labels P-256 'weaker'; Chrome table column 'move away' (ctlogs.dev, Nov 2026).")

# ---------- 7. Coverage: use case x adjacent technology x channel ----------
print()
print("(7) USE CASE x ADJACENT TECHNOLOGY x CHANNEL")
rows = [
    ("TLS/X.509 web PKI",      "CT logs + key clustering; CA intermediates", "one crack = every cert sharing the key; fleet-amortized (1)"),
    ("Passkeys / WebAuthn",    "platform sync + breach correlation",          "7e9 ES256 keys; per-rp keys, all full-entropy (5)"),
    ("Blockchains (k1 carrier)","public r-values + reuse checkers",           "repeated-r scan O(N); reuse = two divisions (s67 C1)"),
    ("DNSSEC",                 "offline signing, zone/KSK reuse",             "few keys, huge signing volume -> hardest pre-key amortization"),
    ("SSH fleets",             "known_hosts + repeated-key history",          "Debian-style support axis below m*; identity clustering above"),
    ("JOSE/OIDC tokens",       "RFC 6979 determinism",                        "identical signature bytes -> correlation vector (5)"),
    ("HSM/TPM/Secure Enclave", "attestation + generation entropy audits",     "support-axis audit; side channels hit the implementation"),
    ("Hybrid PQ TLS",          "X25519MLKEM768 already live",                 "signatures unbroken-ward: 0 ML-DSA certs -> ECDLP binds (6)"),
    ("P-384/521 migration",    "CA defaults + browser tables",                "buys 2^23.7 bits (256->384); lead grows, wave still wins (2)"),
]
for a, b, c in rows:
    print(f"    {a:<24} + {b:<38} -> {c}")

# ---------- 8. Verdict line ----------
print()
print("(8) VERDICT LINE: every popular use case rides the same 256-bit carrier; the adjacent")
print("    technologies don't change the ECDLP cost -- they EXPOSE keys (reuse scans, key")
print("    clustering, deterministic-signature correlation) or AMORTIZE the attack (fleet")
print("    pre-priming over static keys). N stays b-blind: 806.7M leaves and 7e9 passkeys")
print("    share one mechanism keyed to size, and P-521 -- the 'spared' curve -- guards 674")
print("    certificates. UNSUPPORTED (0.9) holds, section 24 through 56.")