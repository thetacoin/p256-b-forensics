import sympy, random
from sympy import isprime, factorint
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
print("sympy.isprime(N) =", isprime(N))

def miller_rabin(n, bases):
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
random.seed(12345)
bases = [random.randrange(2, N - 1) for _ in range(60)]
print("Miller-Rabin, 60 random bases:", miller_rabin(N, bases))
print("2^(N-1) mod N == 1 (Fermat base 2)?", pow(2, N-1, N) == 1)
print("factorint(N) =", factorint(N))