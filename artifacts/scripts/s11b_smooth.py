import math, time
from sympy import isprime, factorint
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291

def primes_upto(b):
    sieve = bytearray([1])*(b+1); sieve[0]=sieve[1]=0
    for i in range(2,int(b**0.5)+1):
        if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
    return [i for i in range(2,b+1) if sieve[i]]

PR1 = primes_upto(10**6)
print("primes <= 1e6:", len(PR1))

def smooth_frac(M, B_primes):
    """fraction of M captured by B-smooth part, log-scaled: log(gcd)/log(M)"""
    Sm = 1
    for q in B_primes:
        qe = q
        while qe*q <= M: qe *= q
        Sm = (Sm * qe) % M if M else 1
        # multiply-mod: keep Sm bounded
    g = math.gcd(Sm, M)
    return math.log(g)/math.log(M) if g > 1 else 0.0

# cofactor primality from s2b
c1 = 7344966677129184638519880103765164295011527909837875770095752471205629231
c2 = 6968493503929419913327584823497499729992267653766755864703879211479882451
print("largest factor of N-1 prime? (BPSW):", isprime(c1), "bits:", c1.bit_length())
print("largest factor of N+1 prime? (BPSW):", isprime(c2), "bits:", c2.bit_length())
print("B1=1e6-smooth fraction of N-1:", smooth_frac(N-1, PR1))
print("B1=1e6-smooth fraction of N+1:", smooth_frac(N+1, PR1))

# Pocklington-style check skipped (no ECM available); record largest known factors.

# H6 numerology (Tier D)
s = str(N)
from collections import Counter
cnt = Counter(s[i:i+6] for i in range(len(s)-5))
print("most common 6-digit blocks:", cnt.most_common(3))
print("palindromic 9-digit window exists?", any(s[i:i+9] == s[i:i+9][::-1] for i in range(len(s)-8)))
b3 = []; x = N
while x: b3.append(x % 3); x //= 3
import itertools
print("base-3 length:", len(b3), "| longest run of identical base-3 digits:", max((sum(1 for _ in g) for _, g in itertools.groupby(b3)), default=0))
b60 = []; x = N
while x: b60.append(x % 60); x //= 60
print("base-60 length:", len(b60), "| longest run:", max((sum(1 for _ in g) for _, g in itertools.groupby(b60)), default=0))
print("N/2^256 =", N / 2**256)
print("isqrt(N)^2 == N?", math.isqrt(N)**2 == N)
# N vs 3^k, k!, binomials (coarse)
pw3 = 3**int(math.log(N,3))
print("N vs nearest 3^k ratio:", N / pw3)
print("N vs 2^k ratio:", N / 2**254)