import math, gmpy2
p = 115792089210356248762697446949407573530086143415290314195533631308867097853951
n = 115792089210356248762697446949407573529996955224135760342422259061068512044369
t = p + 1 - n   # trace of Frobenius, #E = p + 1 - t
print("#E = n, trace t = p+1-n =", t)
print("anomalous (#E == p)?", n == p)
print("supersingular (t ≡ 0 mod p)?", t % p == 0)
D = t*t - 4*p
print("discriminant D = t^2-4p =", D)
negD = -D
# write -D = m * s^2 for each Heegner d in {-3,-4,-7,-8,-11,-19,-43,-67,-163}: check if (-D)/d is a perfect square
for d in (3,4,7,8,11,19,43,67,163):
    q = negD // d
    r, ex = gmpy2.iroot(q, 2)
    print(f"d=-{d}: (-D)/{d} perfect square? {ex}", end="; ")
print()
print("t^2-4p < 0?", D < 0, " |D| bits:", abs(D).bit_length())
print("cofactor h = 1 (library) => prime-order group; small-subgroup attacks: none")
print("embedding degree: prime field F_p => k = 1; no pairing transfer target F_{p^k} of larger size")