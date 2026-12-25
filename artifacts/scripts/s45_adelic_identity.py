# s45: N's own adelic identity over K = Q(zeta_3) -- inside the adelic paper's hypothesis class.
# Weights (completion-normalized): complex place d = 2, |N| = N; split pi_7, conj: d = 1, |N| = 7^-2 each;
# inert q: d = 2, |N| = q^-1 each. Identity: 2*log N = 4*log 7 + 2*sum(log q_inert)  <=>  N^2 = 7^4 * Pi^2.
import math
from sympy import isprime
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
P7, Q1, Q2, P201 = 7, 803819, 347010047, 3004036748305099236745956160048833184766710530397903925685263
assert P7*P7*Q1*Q2*P201 == N and all(isprime(x) for x in (Q1, Q2, P201))

def ew_mul(x, y):                     # (a+b*omega)(c+d*omega), omega^2 = -1-omega
    a, b = x; c, d = y
    return (a*c - b*d, a*d + b*c - b*d)
def ew_conj(x):                       # conj(a+b*omega) = a + b*omega^2 = (a-b) - b*omega
    a, b = x
    return (a - b, -b)
def ew_norm(x):
    a, b = x
    return a*a - a*b + b*b
pi7 = (1, -2)                          # 1 - 2*omega, N(pi_7) = 7 (s44)
prod = ew_mul(pi7, ew_conj(pi7))
print(f"pi_7 = 1 - 2*omega; pi_7 * conj(pi_7) = {prod} (expect (7,0)); N(pi_7) = {ew_norm(pi7)}")
print("(N) = (pi_7)^2 * (conj(pi_7))^2 * (803819) * (347010047) * (P201); inert primes stay prime (residue degree 2)")
lhs = 2*math.log(N)
rhs = 4*math.log(P7) + 2*(math.log(Q1) + math.log(Q2) + math.log(P201))
print(f"product form (15 digits): lhs = {lhs:.12f}; rhs = {rhs:.12f}; diff = {lhs-rhs:.3e}")
print(f"exact integer check: N^2 == 7^4 * (Q1*Q2*P201)^2 : {N*N == P7**4 * (Q1*Q2*P201)**2}")
print("reading: the split place 7 carries weight -4*log 7, exactly cancelling +4*log 7 from N's 7^2;")
print("the three inert factors cancel pairwise (d = 2 vs |N|_q = q^-1). This is the scalar case of the")
print("adelic comparison ('for scalars the comparison gives the product formula'), over the session's field.")