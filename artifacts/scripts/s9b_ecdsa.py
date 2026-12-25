import ecdsa.curves
from sympy import isprime
c = ecdsa.curves.NIST256p.curve
p, a, b = c.p, c.a, c.b
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
print("library p =", p); print("library a =", a); print("library b = N?", b == N)
n = int.from_bytes(ecdsa.curves.NIST256p.order, 'big')
print("library n decimal =", n)
print("library n hex =", hex(n))
print("n prime?", isprime(n))
pt = ecdsa.curves.NIST256p.point  # compressed or uncompressed hex string
print("library generator point hex =", pt.hex() if isinstance(pt, bytes) else pt)
# decompress x-coordinate
h = pt.hex() if isinstance(pt, bytes) else pt
# try: uncompressed 04||x||y or compressed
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