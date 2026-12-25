# s21: ATG pricing of the ECDSA VERIFICATION map vs the SIGNING map
import math
from ecdsa.curves import SECP256k1
n2 = int(SECP256k1.order)
L = math.log2(n2)
print("log2(n2) =", L)
# Signing: one shared 256-bit triple (k, d, z->r) across THREE sites (signer, verifier, message)
w_sign_triangle = 1.5 * L
print("SIGNING, 3-site broadcast (unit triangle, half-perimeter 3/2):", w_sign_triangle)
# Verification: u1 = z*s^-1, u2 = r*s^-1. The shared object is s^-1, consumed TWICE.
# Reading A: broadcast of s^-1 to the same three sites -> same triangle price.
w_verif_broadcast = 1.5 * L
# Reading B: two pairwise wires (s-site to each product site), distance 1, each carrying log2(n2) values
w_verif_wires = 2 * (1.0 * L)
# Reading C: if Q is treated as already public (dG known), only one wire s^-1 -> two scalars is still two shares
print("VERIFICATION, broadcast reading:", w_verif_broadcast)
print("VERIFICATION, double-wire reading:", w_verif_wires)
print("3n/2 floor with n=256:", 3*256/2)
print("=> verification prices AT or ABOVE 3n/2 under both consistent readings; no discount found.")
print("signing minus verification (double-wire):", w_verif_wires - w_sign_triangle)