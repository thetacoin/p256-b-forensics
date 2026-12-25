# s44: Q(zeta_3) instantiation push -- three computed layers.
# (1) our Gauss-reduced split basis vs Hal Finney's published Eisenstein basis (libsecp256k1 words)
# (2) beta = reduction of omega in Z[omega]; tau = 1 - omega, its order in the curve field
# (3) Eisenstein adelic fingerprint of N's prime factors (split/inert mod 3, representations)
import math
from sympy import isprime, sqrt_mod, factorint

# ---------- (1) published basis cross-check ----------
n2 = 115792089237316195423570985008687907852837564279074904382605163141518161494337
lam_lib = int("5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72", 16)
a1 = int("3086D221A7D46BCDE86C90E49284EB15", 16)
b1 = -int("E4437ED6010E88286F547FA90ABFE4C3E4", 16)
a2 = int("0114CA50F7A8E2F3F657C1108D9D44CFD8", 16)
b2 = a1
for tag, lam in (("lam_lib", lam_lib), ("lam_lib^2", lam_lib*lam_lib % n2)):
    r1 = (a1 + b1*lam) % n2
    r2 = (a2 + b2*lam) % n2
    print(f"(1) relations with {tag}: a1+b1*lam = {r1}; a2+b2*lam = {r2}")
det = a1*b2 - a2*b1
print(f"(1) lattice determinant |a1*b2 - a2*b1| = {abs(det)}; n2 = {n2}; equal: {abs(det) == n2}")

def round_div(a, b): return (2*a + b)//(2*b)
def gauss(f1, f2):
    while True:
        n1 = f1[0]*f1[0] + f1[1]*f1[1]; n2_ = f2[0]*f2[0] + f2[1]*f2[1]
        if n2_ < n1: f1, f2 = f2, f1; n1, n2_ = n2_, n1
        if n2_ == 0: break
        mu = round_div(2*(f1[0]*f2[0] + f1[1]*f2[1]), 2*n1)
        f2 = (f2[0] - mu*f1[0], f2[1] - mu*f1[1])
        if f2[0]*f2[0] + f2[1]*f2[1] >= n1: break
    return f1, f2
for tag, lam in (("lam_lib", lam_lib), ("lam_lib^2", lam_lib*lam_lib % n2)):
    lb = lam if lam <= n2//2 else lam - n2
    F1, F2 = gauss((n2, 0), (-lb, 1))
    nF1 = math.isqrt(F1[0]*F1[0] + F1[1]*F1[1]); nF2 = math.isqrt(F2[0]*F2[0] + F2[1]*F2[1])
    na = math.isqrt(a1*a1 + b1*b1); nb = math.isqrt(a2*a2 + b2*b2)
    match = None
    for nm, F in (("F1", F1), ("F2", F2)):
        for vn, V in (("(a1,b1)", (a1, b1)), ("-(a1,b1)", (-a1, -b1)),
                      ("(a2,b2)", (a2, b2)), ("-(a2,b2)", (-a2, -b2))):
            if F == V: match = (nm, vn)
    print(f"(1) {tag}: our reduced norms ({nF1}, {nF2}); published norms ({na}, {nb}); "
          f"exact +-vector match: {match}; norm multiset match: {sorted((nF1,nF2)) == sorted((na,nb))}")

# ---------- (2) omega -> beta, tau in the curve field ----------
p = 68719476997
assert isprime(p) and p % 3 == 1
s = sqrt_mod(-3 % p, p)
inv2 = pow(2, p-2, p)
w1 = ((-1 + s) * inv2) % p          # reduction of omega = (-1+sqrt(-3))/2
w2 = ((-1 - s) * inv2) % p          # reduction of omega^2
assert w1*w1 % p == w2 and w1 != w2 and pow(w1, 3, p) == 1 and pow(w2, 3, p) == 1
print(f"(2) omega reduction: w1^2 = w2, both order 3 in F_p: True (beta = the reduction of omega)")
# tau = 1 - omega: symbolic norm N(tau) = 3 in Z[omega]
om = (-1, 1)   # (re, im) of omega as (-1 + i*sqrt3)/2 -> represent a+b*omega symbolically
def ew_mul(x, y):                    # (a + b*omega)*(c + d*omega), omega^2 = -1 - omega
    a, b = x; c, d = y
    return (a*c - b*d, a*d + b*c - b*d)
def ew_norm(x):
    a, b = x
    return a*a - a*b + b*b           # N(a+b*omega) = a^2 - ab + b^2
tau = (1, -1)                          # 1 - omega = 1 + (-1)*omega in (a, b) coords
print(f"(2) N(tau) = N(1 - omega) = {ew_norm((1, -1))} (expect 3)")
tt = (1 - w1) % p                    # tau mod the prime above p
tt2 = (1 - w2) % p
fm1 = factorint(p - 1)
def mult_order(x):
    o = p - 1
    for q in fm1:
        while o % q == 0 and pow(x, o//q, p) == 1: o //= q
    return o
print(f"(2) order of tau mod p: {mult_order(tt)} (conjugate {mult_order(tt2)}); p-1 = {p-1}")
print(f"(2) tau^3 symbolic: (1-w)^3 = -3(1+2w); N(tau^3) = {ew_norm((-3, -6))}; equals 3^3: {ew_norm((-3,-6)) == 27}")

# ---------- (3) Eisenstein adelic fingerprint of N ----------
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
facs = [7, 803819, 347010047, 3004036748305099236745956160048833184766710530397903925685263]
assert 7*7*803819*347010047*facs[3] == N
for q in facs:
    m3 = q % 3
    status = "RAMIFIED (q=3)" if m3 == 0 else ("SPLIT (q = 1 mod 3)" if m3 == 1 else "INERT (q = 2 mod 3)")
    rep = ""
    if m3 == 1 and q < 10**9:
        lim = math.isqrt(q)
        for L in range(1 - 3*lim, lim + 1, 3):
            dd = q - L*L
            if dd >= 0 and dd % 3 == 0:
                M = math.isqrt(dd//3)
                if M*M*3 == dd and M > 0:
                    rep = f"; q = {L}^2 + 3*{M}^2 (L = 1 mod 3)"; break
    print(f"(3) q = {q}: q mod 3 = {m3} -> {status}{rep}")
print("(3) summary: place 7 splits with Eisenstein coordinates: pi_7 = 1 - 2*omega, "
      f"N(pi_7) = {ew_norm((1, -2))} (expect 7); the d = -3 distinguished place of s29/s35 "
      "now has an explicit algebraic integer; all other prime factors of N are INERT in Q(zeta_3)")