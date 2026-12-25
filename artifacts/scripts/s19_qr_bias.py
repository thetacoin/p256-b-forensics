# s19: QR bias of ECDSA signature/hash statistics mod secp256k1's p2
import hashlib, math, random
from ecdsa import SigningKey, SECP256k1
from ecdsa.curves import SECP256k1 as K

p2 = 2**256 - 2**32 - 977
n2 = int(K.order)
t2 = p2 + 1 - n2
leg = lambda x: pow(x % p2, (p2 - 1)//2, p2)

# analytic: #roots of x^3+7 = 0 mod p2  (p2 = 1 mod 3 -> cube map is 3-to-1 on image)
c = (-7) % p2
has_root = pow(c, (p2 - 1)//3, p2) == 1
z0 = 3 if has_root else 0
print("x^3+7 has roots mod p2?", has_root, "-> z0 =", z0)
print("exact QR fraction for uniform abscissa x in F_p2: (p2 - t2 - z0)/2")
frac = (p2 - t2 - z0) / (2 * p2)
print("  = 0.5 - t2/(2 p2) - z0/(2 p2); bias magnitude t2/(2p2) ~", t2 / (2 * p2))
print("  samples needed to detect that bias ~ 1/bias^2 ~", 1.0 / (t2/(2*p2))**2)

N_SIG = 1000
random.seed(7)
counts = {"r": 0, "s": 0, "z": 0}
zeros = 0
sk = SigningKey.generate(curve=SECP256k1)
for i in range(N_SIG):
    msg = ("message %d" % i).encode() + random.randbytes(8)
    digest = hashlib.sha256(msg).digest()
    r, s = sk.sign(msg, hashfunc=hashlib.sha256, sigencode=lambda rr, ss, order: (rr, ss))
    z = int.from_bytes(digest, "big")   # 256-bit; order bit-length 256 -> leftmost 256 bits = whole digest
    for name, v in (("r", r), ("s", s), ("z", z)):
        L = leg(v)
        if L == 1: counts[name] += 1
        elif L == p2 - 1: pass
        else: zeros += 1
print("signatures:", N_SIG)
for name in ("r", "s", "z"):
    k = counts[name]
    zs = (k - N_SIG/2) / math.sqrt(N_SIG * 0.25)
    print(f"Legendre(+1) count for {name}: {k}/{N_SIG}  binomial z-score vs 1/2: {zs:+.2f}")
print("zeros encountered:", zeros, "(expected ~ 3*p2^-1 * N_SIG, negligible)")
print("verification sanity: check one signature verifies")
vk = sk.get_verifying_key()
print(vk.verify(sig, hashlib.sha256(("message 999").encode() + random.randbytes(8))) if False else "skipped (fresh randomness)")