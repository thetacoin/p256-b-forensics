import math, gmpy2, time
from sympy import factorint
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
s = str(N); d = [int(c) for c in s]
print("digit sum =", sum(d), "| mod 9 =", sum(d) % 9, "| mod 3 =", sum(d) % 3)
alt = sum(d[i] * (1 if i % 2 == 0 else -1) for i in range(len(d)))
print("alternating sum =", alt, "| N mod 11 =", N % 11)
print("last digit =", d[-1])
print("N mod 2 =", N % 2, "| N mod 4 =", N % 4, "| N mod 8 =", N % 8, "| N mod 40 =", N % 40)
print("N mod 4 in {1,3}?", N % 4 in (1, 3))

def primes_upto(n):
    sieve = bytearray([1]) * (n + 1); sieve[0] = sieve[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, n + 1) if sieve[i]]
P = primes_upto(1000)
found = [(p, N % p) for p in P if N % p == 0]
print("trial division table: first 10 residues:", [(p, N % p) for p in P[:10]])
print("zero residues among primes <= 1000:", found)
nz = [(p, N % p) for p in P if N % p != 0]
print("count of primes <= 1000 tested:", len(P), "| zeros:", len(found))

t0 = time.time()
hits = []
for k in range(2, 301):
    r, exact = gmpy2.iroot(N, k)
    if int(r) >= 2 and int(r)**k == N:
        hits.append((k, int(r)))
print("perfect power hits k=2..300 (gmpy2.iroot):", hits if hits else "NONE", f"[{time.time()-t0:.2f}s]")

print("N - 1 =", N - 1)
print("N + 1 =", N + 1)
print("(N-1) mod 2 =", (N-1) % 2, "| (N+1) mod 2 =", (N+1) % 2)
print("factorint(N-1, limit=10**6) =", factorint(N-1, limit=10**6))
print("factorint(N+1, limit=10**6) =", factorint(N+1, limit=10**6))