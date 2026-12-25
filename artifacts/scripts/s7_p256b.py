from sympy import isprime
# canonical hex forms (verify primality by computation)
p = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
n = 0xFFFFFFFF00000000000000000000000000000000BCE6FAADA7179E84F3B9CAC2FC632551
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
print("hex(p) =", hex(p)); print("p prime?", isprime(p)); print("p decimal =", p)
print("hex(n) =", hex(n)); print("n prime?", isprime(n)); print("n decimal =", n)
print("p closed form check: 2^256 - 2^224 + 2^192 + 2^128 - 1 == p?", 2**256 - 2**224 + 2**192 + 2**128 - 1 == p)
print("n closed form check: 2^256 - 2^224 + 2^192 + 2^128 - 2^128 + ... skip")
a = p - 3   # a = -3 mod p
b = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
print("b == N?", b == N)
rhs = (pow(N,3,p) + a*N + b) % p
qr = pow(rhs, (p-1)//2, p)
print("Legendre(N^3-3N+b / p) =", qr, "=> QR" if qr == 1 else "=> non-QR" if qr == p-1 else "=> zero")
y = pow(rhs, (p+1)//4, p)
print("p mod 4 =", p % 4, " y^2==rhs?", (y*y)%p == rhs)
print("y =", y)
# order check: n*(N,y) == O ?
def add(P,Q,p):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q:
        lam = (3*P[0]*P[0] - 3) % p * pow(2*P[1], p-2, p) % p
    else:
        lam = (Q[1]-P[1]) % p * pow((Q[0]-P[0])%p, p-2, p) % p
    x = (lam*lam - P[0] - Q[0]) % p
    return (x, (lam*(P[0]-x) - P[1]) % p)
def mul(k,P,p):
    R=None
    while k:
        if k&1: R=add(R,P,p)
        P=add(P,P,p); k>>=1
    return R
print("n*(N,y) =", mul(n,(N,y),p))
print("N vs p: ratio =", N/p, " N vs n: ratio =", N/n)
print("str(n) contains str(N)?", str(n).find(str(N)), " str(N) contains str(n)?", str(N).find(str(n)))