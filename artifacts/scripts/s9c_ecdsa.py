import ecdsa.curves
from sympy import isprime
K = ecdsa.curves.NIST256p
c = K.curve
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
p, a, b = int(c.p()), int(c.a()), int(c.b())
print("library p =", p)
print("library a =", a)
print("library b == N?", b == N)
n = int(K.order)
print("library n decimal =", n)
print("library n hex =", hex(n))
print("n prime?", isprime(n))
pt = K.point
h = pt.hex() if isinstance(pt, bytes) else str(pt)
print("library generator point hex =", h)
if h.startswith("04"):
    x = int(h[2:66], 16)
elif h[:2] in ("02", "03"):
    x = int(h[2:], 16)
else:
    x = int(h[:64], 16)
print("generator Gx =", x)
print("Gx == N?", x == N)
print("N < n?", N < n, " N > n?", N > n)
print("str(n) contains str(N)?", str(n).find(str(N)))
print("N bit_length =", N.bit_length(), " n bit_length =", n.bit_length())
print("p hex =", hex(p))