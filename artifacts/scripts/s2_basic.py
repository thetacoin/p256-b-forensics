import math
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
s = str(N)
d = [int(c) for c in s]
print("digit sum =", sum(d), " mod 9 =", sum(d) % 9, " mod 3 =", sum(d) % 3)
alt = sum(d[i] * (1 if i % 2 == 0 else -1) for i in range(len(d)))
print("alternating sum =", alt, " mod 11 =", alt % 11)
print("N mod 11 =", N % 11, " N mod 9 =", N % 9, " N mod 3 =", N % 3)

print("last digit =", d[-1])
print("N mod 2 =", N % 2, " N mod 4 =", N % 4, " N mod 8 =", N % 8, " N mod 40 =", N % 40)
print("N mod 4 in {1,3}?", N % 4 in (1, 3))

# trial division table to 1000
def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, n + 1) if sieve[i]]
P = primes_upto(1000)
found = []
for p in P:
    r = N % p
    if r == 0:
        found.append(p)
    print(f"N mod {p} = {r}", end=";  ")
print()
print("prime factors <= 1000:", found if found else "NONE")
print("first few residues:", [(p, N % p) for p in P[:10]])

# perfect power check k = 2..300
hits = []
for k in range(2, 301):
    r = round(N ** (1.0 / k))
    for c in (r - 1, r, r + 1):
        if c >= 2 and c**k == N:
            hits.append((k, c))
    # exact integer root via Newton for safety
    if k <= 64:
        c = math.isqrt if k == 2 else None
    # integer k-th root
    def iroot(n, k):
        if n < 2: return n
        x = int(round(n ** (1.0 / k)))
        while x**k > n: x -= 1
        while (x+1)**k <= n: x += 1
        return x
    c = iroot(N, k)
    if c**k == N:
        hits.append((k, c))
print("perfect power hits k=2..300:", hits if hits else "NONE")

print("N - 1 =", N - 1)
print("N + 1 =", N + 1)
print("(N-1) mod 2 =", (N-1) % 2, "(N+1) mod 2 =", (N+1) % 2)