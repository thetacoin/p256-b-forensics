# s16b: fixed evaluation + symmetry check
import sympy, random
from ecdsa.curves import NIST256p
c = NIST256p.curve
p = int(c.p()); a = int(c.a()); b = int(c.b())
x1,x2,x3 = sympy.symbols('x1 x2 x3')
e1 = x1+x2+x3; e2 = x1*x2+x1*x3+x2*x3; e3 = x1*x2*x3
F = sympy.expand((a - e2)**2 - 4*e1*(e3 + b))
diff = sympy.expand(F.subs({x1:x2, x2:x1}) - F)
print("symmetry difference expands to zero?", diff == 0, "| diff =", diff)
diff2 = sympy.expand(F.subs({x1:x3, x3:x2}) - F)
print("x1<->x3 difference zero?", diff2 == 0)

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
Fv = sympy.lambdify((x1,x2,x3), F, 'modules') if hasattr(sympy,'lambdify') else None
def Fval(u,v,w):
    return int(F.subs({x1:u,x2:v,x3:w})) % p
ok=0; trials=20
for _ in range(trials):
    P1,P2 = randpoint(), randpoint()
    S = add(P1,P2)
    if S is None: continue
    P3 = (S[0], (-S[1])%p)
    if Fval(P1[0],P2[0],P3[0]) == 0: ok += 1
print(f"F vanishes on {ok}/{trials} point-sum triples (P1+P2+P3=O)")
bad=0; trials2=20
for _ in range(trials2):
    xs=[random.randrange(1,p) for _ in range(3)]
    if Fval(xs[0],xs[1],xs[2])==0: bad+=1
print(f"control: {bad}/{trials2} random triples vanish (expect ~0)")
print("monomial count:", len(sympy.Poly(F,x1,x2,x3).monoms()))
print("degrees per variable:", [max(m[i] for m in sympy.Poly(F,x1,x2,x3).monoms()) for i in range(3)])