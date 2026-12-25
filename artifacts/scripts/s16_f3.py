# s16: Semaev f3 for P-256, derived from symmetric functions, verified numerically
import sympy, random
from ecdsa.curves import NIST256p
c = NIST256p.curve
p = int(c.p()); a = int(c.a()); b = int(c.b())
N = b
print("curve: p,a,b from library; b == N?", b == N)

x1,x2,x3,x4 = sympy.symbols('x1 x2 x3 x4')
e1 = x1+x2+x3
e2 = x1*x2+x1*x3+x2*x3
e3 = x1*x2*x3
# derivation: line y=lam*x+nu through (x1,y1),(x2,y2); roots x1,x2,x4 of x^3-lam^2 x^2+(a-2 lam nu)x+(b-nu^2)
# e1 = lam^2 ; e2 = a - 2 lam nu ; e3 = nu^2 - b  =>  (a-e2)^2 = 4 e1 (e3 + b)
F = sympy.expand((a - e2)**2 - 4*e1*(e3 + b))
Fp = sympy.Poly(F, x1, x2, x3)
print("F = (a-e2)^2 - 4 e1 (e3+b), monomial support:", Fp.monoms(), )
print("coeffs:", Fp.coeffs())
print("num monomials:", len(Fp.monoms()))
# symmetry check
Fswap = sympy.expand(F.subs({x1:x2, x2:x1}))
print("symmetric in x1<->x2?", sympy.expand(Fswap - F) == 0)

# numerical verification mod p with real point sums
def inv(x): return pow(x, p-2, p)
def add(P,Q):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q: lam = (3*P[0]*P[0]+a)%p*inv(2*P[1])%p
    else: lam = (Q[1]-P[1])%p*inv((Q[0]-P[0])%p)%p
    x=(lam*lam-P[0]-Q[0])%p
    return (x,(lam*(P[0]-x)-P[1])%p)
random.seed(99)
def randpoint():
    while True:
        x = random.randrange(1,p)
        rhs = (pow(x,3,p)+a*x+b)%p
        if pow(rhs,(p-1)//2,p)==1:
            return (x, pow(rhs,(p+1)//4,p))
ok = 0; trials = 20
for _ in range(trials):
    P1, P2 = randpoint(), randpoint()
    S = add(P1,P2)
    if S is None: continue
    P3 = (S[0], (-S[1])%p)   # -S has same x
    val = F(x1=P1[0], x2=P2[0], x3=P3[0]) % p
    if val == 0: ok += 1
print(f"f3 vanishes on {ok}/{trials} point-sum triples (P1+P2+P3=O)")
# control: random triples NOT from point sums
bad = 0; trials2 = 20
for _ in range(trials2):
    xs = [random.randrange(1,p) for _ in range(3)]
    val = F(x1=xs[0], x2=xs[1], x3=xs[2]) % p
    if val == 0: bad += 1
print(f"control: {bad}/{trials2} random triples vanish (expect ~0)")
print("F expanded (partial):", sympy.expand(F))