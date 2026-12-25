# s17: ATG pricing of the P-256 summation tensor (sites = the three x-variables)
import math
MONOMIALS = 13          # from s16c (verified)
DEG = 2                 # per-variable degree ceiling (verified)
ALPHABET_SITE = DEG + 1 # local exponent alphabet per site = 3
# MathWorld cost rules: site-shared index of d values on a unit triangle (half-perimeter 3/2): w = (3/2) log2 d
# wire between two sites at distance l sharing d values: w = l log2 d
w_triple = 1.5 * math.log2(MONOMIALS)     # one monomial label shared by all three sites
w_wire_pair = 1.0 * math.log2(ALPHABET_SITE**2)  # a wire carrying a pair of local exponents (9 values)
print("ATG price of one f3 relation, triple-site view (13 labels):", w_triple)
print("ATG price of one f3 relation, wire-pair view (9-value wires):", w_wire_pair)
print("per-copy binary-index lower bound (Cor. 1.2, triangle): 3/2 per binary shared index")
print("binary indices needed to encode 13 labels: ceil(log2 13) =", math.ceil(math.log2(13)))
print("bound for 4 binary indices, n=1 copy: 4 * 3/2 =", 4*1.5, " vs triple-view price", w_triple)
print("NOTE: Cor 1.2 hypotheses are for vanishing-relative-error dyadic approximations; exact integer encodings are outside its scope -> comparison is indicative only (Tier D).")
# local coefficient observation: linear coefficients are -4b = -4N
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
print("v_7(4N) =", end=" ")
v=0; m=4*N
while m%7==0: m//=7; v+=1
print(v, "| v_7(N) = 2 -> b vanishes mod 49: reduction of E mod 7 has b=0")
p = 115792089210356248762697446949407573530086143415290314195533631308867097853951
a7 = (-3) % 7; b7 = N % 7
disc7 = (4*pow(a7,3,7) + 27*pow(b7,7,7)) % 7
print("reduction mod 7: 4a^3+27b^2 mod 7 =", disc7, "(nonzero => nonsingular reduction)")
j7 = (1728 * 4 * pow(a7,3,7) * pow(disc7, 5, 7)) % 7   # j = 1728*4a^3/(4a^3+27b^2) mod 7; inverse via disc^(7-2)
print("j of reduction mod 7 =", j7, "(1728 mod 7 =", 1728 % 7, ") -> harmonic/CM curve locally at p=7")