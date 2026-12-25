# s59: mechanism arithmetic -- L[1/2,c] exponent table, Rogers-window inversion, generic gap, Ed25519/Curve25519 structure
import math
from fractions import Fraction
from sympy import isprime, sqrt_mod

LN2 = math.log(2)

def exponent2(bits, c):
    # L_b[1/2,c] = exp(c * sqrt(ln b) * sqrt(ln ln b)), b = FIELD SIZE (n ~ 2^bits => ln b = bits*ln2)
    lb = bits * LN2
    return c * math.sqrt(lb) * math.sqrt(math.log(lb)) / LN2   # exponent in base 2: cost = 2^exp

print("(1) L[1/2,c] exponent table (cost = 2^exp), field sizes in bits")
print("bits |  c=sqrt6   c=2      c=sqrt12")
for b in (252, 255, 256, 384, 521):
    row = [exponent2(b, c) for c in (math.sqrt(6), 2.0, math.sqrt(12))]
    print(f"{b:4d} | {row[0]:7.1f}  {row[1]:7.1f}  {row[2]:7.1f}")

print()
print("(2) Kiltz reproduction check: c=2 at 256 bits ->", f"2^{exponent2(256, 2.0):.1f}", "(paper says approx 2^87)")

print()
print("(3) Rogers-window inversion at 256 bits: cost 2^64 and 2^85 correspond to")
for target in (64.0, 85.0):
    c_eff = target * LN2 / (math.sqrt(256 * LN2) * math.sqrt(math.log(256 * LN2)))
    print(f"    2^{target:.0f}  ->  c_eff = {c_eff:.3f}   (published constants: sqrt6 = {math.sqrt(6):.3f}, 2, sqrt12 = {math.sqrt(12):.3f})")

print()
print("(4) Naming-pattern window at c=2: cost(256) =", f"2^{exponent2(256, 2.0):.1f}",
      "; cost(384) =", f"2^{exponent2(384, 2.0):.1f}",
      "; cost(521) =", f"2^{exponent2(521, 2.0):.1f}")
print("    => any attacker budget in [87, 111) kills 256-bit curves and spares P-384/P-521 at the idealized constant")

print()
print("(5) Generic-model gap at 256 bits: Pollard rho ~ 2^128 vs idealized wave 2^87.5 -> gap =",
      f"{128 - exponent2(256, 2.0):.1f} bits")

print()
print("(6) Ed25519/Curve25519 structure (a = -1, d = -121665/121666, p = 2^255 - 19)")
p = 2**255 - 19
print("    p mod 4 =", p % 4, "(p = 1 mod 4 => CM by Z[i] available)")
# j-invariant of the birational Montgomery curve y^2 = x^3 + A x^2 + x, A = 486662
A, B = 486662, 1
b2 = 4 * A
b4 = 2 * B
b6 = 0
b8 = -B * B                      # (b2*b6 - b4^2)/4
c4 = b2 * b2 - 24 * b4
c6 = -b2**3 + 36 * b2 * b4 - 216 * b6
delta = Fraction(c4**3 - c6**2, 1728)
j = Fraction(c4**3, delta.numerator * delta.denominator) if delta != 0 else None
print("    j-invariant (Montgomery form) =", j if abs(j.denominator) > 1 else int(j))
print("    j == 0?", j == 0, "; j == 1728?", j == 1728)
print("    delta = (c4^3 - c6^2)/1728 integer?", delta.denominator == 1)
# sqrt_mod(-1 mod p): the Z[i] endomorphism data (u = sqrt(-1) exists iff p = 1 mod 4)
u = sqrt_mod(-1, p)
print("    sqrt(-1) mod p exists:", u is not None, "; u^2 = -1 check:", (u * u) % p == p - 1)
# base-point order, standard decimal (RFC 7748 / bernstein tables), verified here fresh:
ell = 27742317777372353535851937790883648493
print("    candidate ell bits:", ell.bit_length(), "; isprime(ell):", isprime(ell))
print("    8*ell mod p relation sanity: ell < p:", ell < p, "; p - 8*ell bits:", (p - 8 * ell).bit_length())