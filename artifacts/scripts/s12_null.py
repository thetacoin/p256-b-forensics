import random, math
from sympy import isprime

N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
DIGITS = len(str(N))          # 77, matching N's actual size
DS_MOD3 = sum(int(c) for c in str(N)) % 3   # N's digit-sum residue mod 3
LAST = int(str(N)[-1])        # last digit class (odd, ==1)

def pollard_rho(n, seed):
    rnd = random.Random(seed)
    if n % 2 == 0: return 2
    if isprime(n): return n
    while True:
        x = rnd.randrange(2, n); y = x; c = rnd.randrange(1, n); d = 1
        while d == 1:
            x = (x*x + c) % n
            y = (y*y + c) % n; y = (y*y + c) % n
            d = math.gcd(abs(x-y), n)
            if d == n: break
        if d == n:
            continue
        return d

def smallest_factor(n, cap=10**9, seed=0):
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if n % p == 0: return p
    f = 53
    while f*f <= min(n, 10**6):
        if n % f == 0: return f
        f += 2
    # Pollard rho up to cap
    rnd = random.Random(seed)
    x = rnd.randrange(2, n); y = x; c = rnd.randrange(1, n); d = 1; steps = 0
    while d == 1 and steps < 200000:
        x = (x*x + c) % n
        y = (y*y + c) % n; y = (y*y + c) % n
        d = math.gcd(abs(x-y), n)
        steps += 1
    if d > 1 and d < n:
        d = smallest_factor(d, cap, seed+1) if not isprime(d) else d
        return min(d, cap)
    return None  # no factor found within budget

def smooth_frac(M, B):
    """log-scale smoothness: fraction of log M covered by B-smooth part = log(gcd)/log(M)"""
    def primes_upto(b):
        sieve = bytearray([1])*(b+1); sieve[0]=sieve[1]=0
        for i in range(2,int(b**0.5)+1):
            if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
        return [i for i in range(2,b+1) if sieve[i]]
    Sm = 1
    for q in primes_upto(B):
        qe = q
        while qe*q <= M: qe *= q
        Sm = (Sm * qe) % M
    g = math.gcd(Sm, M)
    return math.log(g)/math.log(M) if g > 1 else 0.0

import gmpy2
def perfect_power(n):
    for k in range(2, 301):
        x, exact = gmpy2.iroot(n, k)
        if int(x) >= 2 and int(x)**k == n: return (k, int(x))
    return None

B1 = 10**6
random.seed(20261223)
stats = []
for t in range(200):
    while True:
        m = random.randrange(10**(DIGITS-1), 10**DIGITS)
        m = m | 1
        if m % 10 == LAST and sum(int(c) for c in str(m)) % 3 == DS_MOD3 and len(str(m)) == DIGITS:
            break
    sf_m = smallest_factor(m)
    sf_m1 = smallest_factor(m-1) if (m-1) % 2 == 0 else 2
    sm_m1 = smooth_frac(m-1, B1)
    sm_mp1 = smooth_frac(m+1, B1)
    pp = perfect_power(m)
    stats.append((sf_m, sm_m1, sm_mp1, pp))

# N itself
sf_N = smallest_factor(N)
sf_Nm1 = smallest_factor(N-1)
sm_Nm1 = smooth_frac(N-1, B1)
sm_Np1 = smooth_frac(N+1, B1)
pp_N = perfect_power(N)
print("N: smallest factor =", sf_N, "| smoothfrac(N-1,B1=1e6) =", sm_Nm1, "| smoothfrac(N+1,B1) =", sm_Np1, "| perfect power:", pp_N)

import statistics
sfs = [s[0] for s in stats if s[0] is not None]
print("null model: samples =", len(stats))
print("smallest-factor found in", len(sfs), "/", len(stats))
if sfs:
    print("min/median/max smallest factor:", min(sfs), statistics.median(sfs), max(sfs))
    rank = sum(1 for x in sfs if x <= sf_N)/len(sfs)
    print("percentile of N's smallest factor (if N's factor <= all nulls?):", rank)
sm1s = [s[1] for s in stats]; sp1s = [s[2] for s in stats]
print("smoothfrac null: mean m-1 =", statistics.mean(sm1s), " mean m+1 =", statistics.mean(sp1s))
print("N smoothfrac m-1 =", sm_Nm1, " -> percentile among null m-1:", sum(1 for x in sm1s if x <= sm_Nm1)/len(sm1s))
print("N smoothfrac m+1 =", sm_Np1, " -> percentile among null m+1:", sum(1 for x in sp1s if x <= sm_Np1)/len(sm1s))
pp_hits = sum(1 for s in stats if s[3])
print("perfect power hits in null:", pp_hits, "/", len(stats), " N hit:", pp_N)
# digit counts identical by construction
print("digit counts all == ", DIGITS)