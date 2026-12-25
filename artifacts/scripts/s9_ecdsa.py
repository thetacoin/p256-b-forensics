# External catalog check via the 'ecdsa' Python package curve table
import ecdsa, ecdsa.curves
c = ecdsa.curves.NIST256p
print("curve:", c.curve)
print("a bytes:", c.a.encode().hex())
print("b bytes:", c.b.encode().hex())
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
b_int = int.from_bytes(c.b, 'big')
print("library b == N?", b_int == N)
p_int = int.from_bytes(c.p, 'big'); n_int = int.from_bytes(c.order, 'big')
print("p from library == 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF?",
      p_int == 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF)
print("library n decimal =", n_int)
print("library n hex =", hex(n_int))
from sympy import isprime
print("library n prime?", isprime(n_int))
gx = int.from_bytes(c.fx, 'big') if hasattr(c, 'fx') else None
print("generator Gx (library) =", hex(gx) if gx else c.point.hex())
print("Gx == N?", (gx == N) if gx else None)
print("N < n?", N < n_int, "N > n?", N > n_int)
print("str(n) contains str(N)?", str(n_int).find(str(N)))