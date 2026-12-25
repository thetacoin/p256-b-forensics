import random, math
from sympy import isprime
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291

def pollard_rho(n, seed=1):
    rnd = random.Random(seed)
    if n % 2 == 0: return 2
    while True:
        x = rnd.randrange(2, n); y = x; c = rnd.randrange(1, n); d = 1
        while d == 1:
            x = (x*x + c) % n
            y = (y*y + c) % n; y = (y*y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n: return d

def smallest_factor(n, limit=10**6):
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return p
    # trial division to 10^4
    f = 41
    while f < 10**4 and f*f <= n:
        if n % f == 0: return f
        f += 2
    d = pollard_rho(n)
    return d

def p_minus_1(n, B):
    # Pollard p-1: find factor whose p-1 is B-smooth; return largest prime factor found
    best = None
    m = 2
    for q in range(2, B):
        if not isprime(q): continue
        qk = q
        while qk <= n and qk * q <= 2 * n:
            qk *= q
        g = math.gcd(qk**0 if False else pow(qk, 1, n), 0)  # placeholder
        m = pow(q, 1, n)
    # simpler: accumulate F = prod q^e with q^e <= n, e up to floor(log_q n); gcd(F, n)
    F = 1
    for q in range(2, B):
        if not isprime(q): continue
        qe = q
        while qe * q <= n:
            qe *= q
        F *= qe
        g = math.gcd(F % n, n)
        if g != 1 and g != n:
            return g
        if g == n:
            return None
    return None

# cheaper smoothness measure: F(B) = prod_{q<=B} q^{floor(log_q M)} with M = N±1, gcd(F,M)
def smoothness_rank(M, B):
    """largest divisor of M that is B-smooth, via iterating primes <= B accumulating exponents"""
    def primes_upto(b):
        sieve = bytearray([1])*(b+1); sieve[0]=sieve[1]=0
        for i in range(2,int(b**0.5)+1):
            if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
        return [i for i in range(2,b+1) if sieve[i]]
    Sm = 1
    for q in primes_upto(B):
        qe = q
        while qe*q <= M:
            qe *= q
        Sm *= qe
    g = math.gcd(Sm % M if Sm > M else Sm, M)
    # fraction: how much of M's prime factors are <= B; approx = g/M exponentially meaningless; use log measure:
    return g

M1, Mp1 = N - 1, N + 1
print("N-1 even?", M1 % 2 == 0)
print("smallest factor of N-1:", smallest_factor(M1))
print("smallest factor of N+1:", smallest_factor(Mp1))

# factor N-1, N+1 partially with rho + isprime of cofactor (timebox: quick)
def trial(n, upto=10**6):
    f = {}
    for p in range(2, upto):
        if p*p > n: break
        # only test primes cheaply: use sieve small
    return f
# simple: peel small primes with sympy trial div via factorint(limit=...)
from sympy import factorint
print("factorint(N-1, limit=10**7) =", factorint(M1, limit=10**7))
print("factorint(N+1, limit=10**7) =", factorint(Mp1, limit=10**7))

print("smoothness gcd(F(1e6), N-1) =", smoothness_rank(M1, 10**6))
print("smoothness gcd(F(1e6), N+1) =", smoothness_rank(Mp1, 10**6))

# H6 numerology (Tier D)
s = str(N)
print("digit count:", len(s))
# repeated blocks
rep = [s[i:i+6] for i in range(0, len(s)-5)]
from collections import Counter
cnt = Counter(rep)
print("most common 6-digit blocks:", cnt.most_common(3))
print("palindromic 9-digit window exists?", any(s[i:i+9] == s[i:i+9][::-1] for i in range(len(s)-8)))
print("N mod 3^k patterns:", [N % 3**k for k in (1,2,3)])
print("base-3 digit count:", len(format(N, 'o')) if False else 0)
b3 = []
x = N
while x: b3.append(x % 3); x //= 3
print("base-3 length:", len(b3), " runs of identical base-3 digits:", max((sum(1 for _ in g) for _, g in __import__('itertools').groupby(b3)), default=0))
b60 = []
x = N
while x: b60.append(x % 60); x //= 60
print("base-60 length:", len(b60))
# rational / sqrt check
r = N / 2**256
print("N/2^256 =", r)
print("sqrt(N) floor^2 == N?", math.isqrt(N)**2 == N)