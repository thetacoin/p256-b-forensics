# s23: two-error battery over the RNGs actually present on this system
import hashlib, math, os, random, time
p2 = 2**256 - 2**32 - 977
leg = lambda v: pow(v % p2, (p2 - 1)//2, p2)

def battery(name, gen, n=2000):
    vals = [gen() for _ in range(n)]
    # alpha-type probe: Legendre bias mod p2
    q = sum(1 for v in vals if leg(v) == 1)
    z_leg = (q - n/2) / math.sqrt(n * 0.25)
    # beta-type probes: divisibility structure
    tz = sum((v & -v).bit_length() - 1 for v in vals) / n     # mean trailing zeros (uniform: ~1)
    low8 = sum(1 for v in vals if v % 256 == 0)               # expected n/256
    # small-prime divisibility chi-square mod 7
    cnt = [0]*7
    for v in vals: cnt[v % 7] += 1
    exp = n/7
    chi7 = sum((c-exp)**2/exp for c in cnt)
    # state-collision probe: distinctness (catches PS3/Debian class)
    distinct = len(set(vals))
    maxbit = max(v.bit_length() for v in vals)
    print(f"{name:34s} QR {q}/{n} z={z_leg:+.2f} | meanTrailZeros {tz:.2f} | v%256==0: {low8} (exp {n/256:.1f}) | chi2_7 {chi7:.1f} (df 6) | distinct {distinct}/{n} | maxbits {maxbit}")

# 1. Windows CNG via os.urandom
battery("os.urandom (Windows CNG)", lambda: int.from_bytes(os.urandom(32), "big"))
# 2. Mersenne Twister, good seed (Python random default)
r1 = random.Random()
battery("MT19937 default seed (random.Random)", lambda: r1.getrandbits(256))
# 3. Mersenne Twister, FIXED small seed (embedded-firmware style)
r2 = random.Random(12345)
battery("MT19937 fixed seed 12345", lambda: r2.getrandbits(256))
# 4. Debian-style entropy starvation: 16-bit output space
ctr = 0
def starved():
    global ctr
    v = (1234 + ctr) % 65536   # pid/time-class 16-bit pool
    ctr += 1
    return v                   # high bits all zero -> divisibility by 2^192 fires
battery("starved 16-bit pool (Debian-class)", starved)
# 5. Counter-mode hash DRBG (SP 800-90 CTR/HashDRBG style)
ctr2 = 0
def drbg():
    global ctr2
    ctr2 += 1
    return int.from_bytes(hashlib.sha256(ctr2.to_bytes(8, "big")).digest(), "big")
battery("SHA-256 counter DRBG", drbg)
# 6. Clock-seeded MT (Android-style low-entropy seeding), 15-bit seed
r3 = random.Random(int(time.time_ns()) % 32768)
battery("MT19937 15-bit clock seed", lambda: r3.getrandbits(256))
print("probes: QR z-score ~ alpha (norm/congruence bias); trailing zeros, v%256, chi2_7 ~ beta (divisibility); distinctness ~ state-collision class OUTSIDE the two-error budget.")