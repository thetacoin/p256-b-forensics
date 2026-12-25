# s30: the Aut-orbit ATG tensor + literal application of the two-error bound
import math
from ecdsa.curves import SECP256k1
from sympy.ntheory.residue_ntheory import sqrt_mod

p2 = 2**256 - 2**32 - 977
n2 = int(SECP256k1.order)
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
rhs = (pow(N,3,p2)+7) % p2
y = pow(rhs,(p2+1)//4,p2)
Q = (N, y)
s_p = sqrt_mod(-3 % p2, p2); inv2p = pow(2, p2-2, p2)
beta = ((s_p - 1) * inv2p) % p2
s_n = sqrt_mod(-3 % n2, n2); inv2 = pow(2, n2-2, n2)
lam = ((s_n - 1) * inv2) % n2          # eigenvalue cube root mod n2 (s25)
assert pow(beta,3,p2)==1 and pow(lam,3,n2)==1

def inv(x): return pow(x, p2-2, p2)
def aadd(P,Qq):
    if P is None: return Qq
    if Qq is None: return P
    if P[0]==Qq[0] and (P[1]+Qq[1])%p2==0: return None
    if P==Qq: l = 3*P[0]*P[0]%p2*inv(2*P[1])%p2
    else: l = (Qq[1]-P[1])%p2*inv((Qq[0]-P[0])%p2)%p2
    x=(l*l-P[0]-Qq[0])%p2
    return (x,(l*(P[0]-x)-P[1])%p2)
def amul(k,P):
    R=None
    while k:
        if k&1: R=aadd(R,P)
        P=aadd(P,P); k>>=1
    return R

# sixth roots of unity mod n2
sixth = [1, lam, lam*lam % n2, n2-1, (n2-lam) % n2, (n2-lam*lam % n2) % n2]
print("all sixth roots satisfy x^6 = 1 mod n2:", all(pow(r,6,n2)==1 for r in sixth))

# map each automorphism alpha_(s,t)(x,y) = (beta^s x, (-1)^t y) to its eigenvalue
rows = []
for s in range(3):
    xs = N * pow(beta, s, p2) % p2
    for t in range(2):
        ys = y if t == 0 else (-y) % p2
        P = (xs, ys)
        found = None
        for r in sixth:
            if amul(r, Q) == P:
                found = r; break
        rows.append((s, t, found))
        print(f"alpha_(s={s},t={t}): eigenvalue found? {found is not None}")
print("all six automorphisms have eigenvalues in the sixth-roots set:", all(r[2] is not None for r in rows))

# ---- build the integer tensors ----
# (a) diagonal 3-tensor D_123(6): Y[i,i,i] = 1, entries in {0,1} subset Z
# (b) eigen-incidence tensor E in Z^{6 x 6 x 2}: E[i, j, t] = 1 iff eigenvalue(alpha_i) == sixth[j] and sign == t
idx = {r: j for j, r in enumerate(sixth)}
E = [[[0]*2 for _ in range(6)] for _ in range(6)]
for i,(s,t,mu) in enumerate(rows):
    E[i][idx[mu]][t] = 1
nonzero = sum(sum(sum(row) for row in mat) for mat in E)
normE = math.sqrt(nonzero)
print("E: shape 6x6x2 = 72 entries, nonzeros =", nonzero, "(one per automorphism), ||E||_F =", round(normE,4))
print("Y = D_123(6): support 6, ||Y||_F =", round(math.sqrt(6),4))

# ---- ATG prices (unit triangle: diam = 1, Delta({123}) = half-perimeter = 3/2; any pair distance 1) ----
wY = 1.5 * math.log2(6)
print("w(Y) = (3/2) log2 6 =", round(wY,4), "bits per shared Aut index")
wE_pairs = 1.0*math.log2(6) + 1.0*math.log2(2)
print("w(E) under pair-decomposition model (D_12(6) wire + D_23(2) wire):", round(wE_pairs,4))
print("class-poly index: h(-3) = 1 -> log h = 0 (price-zero CM); Aut index d = 6 -> log2 6 =", round(math.log2(6),4))

# ---- literal two-error bound on Y: Y = Z + G + L, Z in 2^-b Z, G in 2^q Z, ||L||_F <= eps ||Y||_F ----
# alpha = log(1 + 3 ||L||_F/||Y||_F), beta = b/(b+q); if alpha+beta < 1:
#   (1-alpha-beta)(P(Y)-P(Z)) <= (alpha+beta) diam(S) log D_Y + Delta(S) log 3
D_Y = 6*6*6          # all entries counted, including zeros
diam = 1.0
DeltaS = 1.5
P_Y = wY
def trial(name, b, q, ratioL, P_Z):
    a_nat = math.log(1 + 3*ratioL)
    a_two = math.log2(1 + 3*ratioL)
    beta = b/(b+q) if (b+q) > 0 else 0.0
    for label, alpha in (("ln", a_nat), ("log2", a_two)):
        s = alpha + beta
        fires = s < 1
        rhs_val = s*diam*math.log2(D_Y) + DeltaS*math.log2(3)
        lhs = (1-s)*(P_Y - P_Z) if fires else None
        print(f"{name:28s} b={b} q={q} [{label}] alpha={alpha:.3f} beta={beta:.4f} premise(alpha+beta<1)={fires}"
              + (f"  LHS={lhs:.3f} <= RHS={rhs_val:.3f} -> {lhs <= rhs_val}" if fires else "  (vacuous)"))
trial("Z = 0 (nothing kept)",      0, 1, 1.0,            0.0)
trial("Z = one diagonal entry",    0, 1, math.sqrt(5/6), 0.5*math.log2(6)*0+ (1.0*math.log2(6))/3)  # P(Z) ~ single-site-ish, crude
trial("Z = Y/2 (scaled copy)",     1, 64, 0.5,           P_Y)
trial("Z = Y/2, claimed free",     1, 64, 0.5,           0.0)
trial("Z = exact Y (b=0,q=big)",   0, 64, 0.0,           P_Y)
trial("Z = Y/4, deep congruence",  2, 256, 0.25,         P_Y)

# ---- n-copy scale ----
for n in (64, 256):
    print(f"n = {n} copies: n*w(Y) = {n*wY:.1f} bits of 3-site wire capacity floor")
print("GLV measurement (s27): the EXACT structure (b = 0) delivers 2.01x — consistent with 'exact or expensive'.")

# ---- first non-zero log h: class number of D = -23 with the s28 enumerator ----
def class_number(D):
    cnt = 0
    for a in range(1, math.isqrt(abs(D)//3) + 1):
        for b in range(-a, a+1):
            if (D - b*b) % (4*a) != 0: continue
            c = (b*b - D) // (4*a)
            if c < a: continue
            if a == c and b < 0: continue
            if a < c and abs(b) == a and b < 0: continue
            cnt += 1
    return cnt
print("class number D = -23:", class_number(-23), "-> log2 h =", round(math.log2(class_number(-23)),4), "(first nonzero CM price)")