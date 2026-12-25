# s56: independent re-verification of the published headline constants (fresh code, not re-runs).
import math
from ecdsa import curves
from sympy import factorint, isprime

N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
# (1) precision + hex
print(f"(1) digits = {len(str(N))}; bit_length = {N.bit_length()}; log10 = {math.log10(N):.4f}")
print(f"(1) hex = {hex(N)}")
# (2) factorization, product verified, cofactor primality re-checked fresh
fac = factorint(N)
print(f"(2) factorint: {dict(fac)}")
prod = 1
for p, e in fac.items(): prod *= p**e
print(f"(2) product == N: {prod == N}; P201 isprime: {isprime(3004036748305099236745956160048833184766710530397903925685263)}")
# (3) P-256 identity via the ecdsa library, fresh
c = curves.NIST256p.curve
print(f"(3) library b == N: {c.b() == N}; a = {c.a()}; curve: {c}")
# (4) Eisenstein product form, re-derived
P7, Q1, Q2, P201 = 7, 803819, 347010047, 3004036748305099236745956160048833184766710530397903925685263
print(f"(4) N == 7^2*Q1*Q2*P201: {P7*P7*Q1*Q2*P201 == N}")
print(f"(4) exact N^2 == 7^4*(Q1*Q2*P201)^2: {N*N == P7**4 * (Q1*Q2*P201)**2}")
lhs = 2 * math.log(N); rhs = 4 * math.log(P7) + 2 * (math.log(Q1) + math.log(Q2) + math.log(P201))
print(f"(4) product-form diff = {lhs - rhs:.3e}")
# (5) residue classes of N's factors mod 3 (split/inert) and mod 49
for q in (P7, Q1, Q2, P201):
    print(f"(5) {q} mod 3 = {q % 3}")
print(f"(5) N mod 49 = {N % 49}; N mod 3 = {N % 3}")
# (6) comparison constants, re-derived from the definitions
W = 1.5; q = 6
print(f"(6) H(Y) = W ln 6 = {W * math.log(6):.6f}; h_inf(Y) = 0.5 ln 6 = {0.5 * math.log(6):.6f}")
d = [(7, 2), (803819, 1)]
for lam in (1.0, 2.0):
    tot = 2 * 0.5 * (math.log(2) - math.log(7 ** (-2 * lam) + 1)) + 1.0 * (math.log(2) - math.log(803819 ** (-lam) + 1))
    print(f"(6) lambda = {lam}: K-weighted loss = {tot:.6f}")
print(f"(6) w1 = W log2 6 = {W * math.log(6) / math.log(2):.4f}; Delta log2 3 = 1.5 log2 3 = {1.5 * math.log(3) / math.log(2):.4f}")
print(f"(6) f* = 8/9 = {8/9:.6f}")
print("(7) all headline constants re-derived independently -- cross-check against s*.out values")