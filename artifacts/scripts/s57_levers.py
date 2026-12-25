# s57: lever-sweep computations -- exact j-invariant identity, N+-2 smooth part, 2-adic orders
from sympy import factorint, isprime

N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
P7, Q1, Q2 = 7, 803819, 347010047
P201 = 3004036748305099236745956160048833184766710530397903925685263

# (1) exact j-invariant identity for a = -3
a = -3
num = 1728 * 4 * a ** 3                 # 1728 * 4a^3
den = 4 * a ** 3 + 27 * N ** 2          # 4a^3 + 27b^2
print("(1) j numerator =", num, "; denominator bits =", den.bit_length())
print("(1) den == 27*(N-2)*(N+2):", den == 27 * (N - 2) * (N + 2))
print("(1) j == -2^8*3^3/((N-2)(N+2)) cross-mult:", num * (N - 2) * (N + 2) == -2**8 * 3**3 * den)
x = N - 2
v = 0
while x % 3 == 0:
    x //= 3
    v += 1
print("(1) v_3(N-2) =", v, "; (N+2) mod 3 =", (N + 2) % 3)

# (2) smooth part of N+-2 by trial division to 10^6, cofactor status fresh
def smooth_part(s, B=10**6):
    f = {}
    d = 2
    while d <= B and d * d <= s:
        while s % d == 0:
            f[d] = f.get(d, 0) + 1
            s //= d
        d += 1
    return f, s

for tag, s in (("N-2", N - 2), ("N+2", N + 2)):
    f, c = smooth_part(s)
    print(f"(2) {tag}: smooth part {dict(f)}; cofactor bits {c.bit_length()}; "
          f"cofactor BPSW-prime: {isprime(c) if c > 1 else 'n/a (c=1)'}")

# (3) multiplicative order of 2 modulo each small factor -- any round exponent?
def ord2(q):
    m = q - 1
    fac = factorint(m)
    o = m
    for p, e in fac.items():
        for _ in range(e):
            if pow(2, o // p, q) == 1:
                o //= p
            else:
                break
    return o

for q in (P7, Q1, Q2):
    print(f"(3) ord_2({q}) = {ord2(q)}; factorint({q}-1) = {dict(factorint(q - 1))}")
print(f"(3) 7 = 2^3 - 1 check: {7 == 2**3 - 1}")
print(f"(3) P201-1 bits: {(P201 - 1).bit_length()} (order sweep not run -- timebox)")

# (4) N vs p2 sanity: N < p, ratio scale
p2 = 2**256 - 2**32 - 977
print(f"(4) N < p2: {N < p2}; p2/N ~ {p2 / N:.6f}")