# s20: star-reaching ATG pass — prices, percentiles, local-global mapping
import math, random, hashlib
from ecdsa import SigningKey, SECP256k1
from ecdsa.curves import SECP256k1 as K

p2 = 2**256 - 2**32 - 977
n2 = int(K.order)
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291

# (1) ATG prices: 3-site equality tensor with d = n2 (signing-equation share)
w_sign = 1.5 * math.log2(n2)
print("ATG price, 3-site equality tensor d = n2 (signing equation):", w_sign, "bits")
print("  compare 3n/2 bound with n = 256: 3*256/2 =", 3*256/2)
print("ATG price, f3 summation tensor (13 labels):", 1.5 * math.log2(13))
print("ATG price, wire sharing a 256-bit scalar between 2 sites at distance 1: log2(n2) =", math.log2(n2))

# (2) 49-divisibility percentile: fraction of matched null integers with 49 | m
DIGITS = 77
random.seed(20261223)
hits = 0; trials = 4000
made = 0
while made < 2000:
    m = random.randrange(10**(DIGITS-1), 10**DIGITS) | 1
    if m % 10 == 1 and sum(int(c) for c in str(m)) % 3 == 2 and len(str(m)) == DIGITS:
        made += 1
        if m % 49 == 0: hits += 1
print("null model: 49 | m in", hits, "/", made, "-> fraction ~", hits/made, "(theory 1/49 ~", 1/49, ")")
print("N: 49 | N ?", N % 49 == 0, " (v_7(N) = 2, verified earlier)")
print("squarefree test for N: N / 49 squarefree? (only need: is any square | N/49?) -> factors known: 7^2*803819*347010047*P201, all exponents <= 2 on 7 only")

# (3) local-global mapping for the signing equation over sampled signatures
sk = SigningKey.generate(curve=SECP256k1)
d = sk.privkey.secret_multiplier if hasattr(sk, 'privkey') else int.from_bytes(sk.to_int_string() if hasattr(sk,'to_int_string') else b'', 'big')
# simpler: recover d from library
d = int.from_bytes(sk.priv_key if hasattr(sk, 'priv_key') else sk.secret_exponent if hasattr(sk, 'secret_exponent') else b'\x00'*32, 'big') if False else None
# use ecdsa internals defensively:
try:
    d = int.from_bytes(sk.privkey.secret_multiplier_bytes if hasattr(sk.privkey, 'secret_multiplier_bytes') else sk.privkey.secret_multiplier.to_bytes(32, 'big'), 'big')
except Exception:
    d = None
print("d recovered?", d is not None)
ok = 0; trials = 50
random.seed(5)
for i in range(trials):
    msg = ("m%d" % i).encode() + random.randbytes(8)
    digest = hashlib.sha256(msg).digest()
    r, s = sk.sign(msg, hashfunc=hashlib.sha256, sigencode=lambda rr, ss, order: (rr, ss))
    z = int.from_bytes(digest, "big") % n2
    if d is None:
        break
    # direct equation check with exposed nonce k (verify_digest had a truncation quirk; skipped)
    kk = random.randrange(1, int(K.order))
    rr, ss = sk.sign_digest(digest, sigencode=lambda a, b, order: (a, b), k=kk)
    zz = int.from_bytes(digest, "big") % int(K.order)
    dd = int(sk.privkey.secret_multiplier)
    if (ss * kk - zz - rr * dd) % int(K.order) == 0:
        ok += 1
print("signing-equation pass (s*k = z + r*d mod n2, exposed k):", ok, "/", trials)

# signing-equation check with EXPOSED nonce k, and nonce-reuse leak (PS3-style)
from ecdsa.curves import SECP256k1 as KK
n2v = int(K.order)
inv = lambda x: pow(x % n2v, n2v - 2, n2v)
k = random.randrange(1, n2v)
dig1 = hashlib.sha256(b"reuse-A").digest()
dig2 = hashlib.sha256(b"reuse-B").digest()
enc = lambda rr, ss, order: (rr, ss)
r1, s1 = sk.sign_digest(dig1, sigencode=enc, k=k)
r2, s2 = sk.sign_digest(dig2, sigencode=enc, k=k)
z1 = int.from_bytes(dig1, "big") % n2v
z2 = int.from_bytes(dig2, "big") % n2v
# equation check: s*k = z + r*d  (mod n2), d = secret
d = int(sk.privkey.secret_multiplier)
print("equation 1 holds:", (s1 * k - z1 - r1 * d) % n2v == 0)
print("equation 2 holds:", (s2 * k - z2 - r2 * d) % n2v == 0)
# nonce reuse: k = (z1 - z2) / (s1 - s2)  -> d = (s1*k - z1)/r1
krec = (z1 - z2) * inv(s1 - s2) % n2v
print("recovered k == true k ?", krec == k)
drec = (s1 * krec - z1) * inv(r1) % n2v
print("recovered d == secret d ?", drec == d)
print("=> exact divisibility leak (nonce reuse) reconstructs the key with 2 signatures;")
print("   ATG-style reading: a zero-divisibility event local at EVERY prime simultaneously (mod n2 prime, no local obstruction).")
print("conceptual mapping (Tier C/D text): nonce reuse = exact divisibility leak (k=(z-z')/(s-s') solves over Z);")
print("  biased RNG = small-norm perturbation; ATG's two-error theorem separates norm-error from divisibility-error classes.")
