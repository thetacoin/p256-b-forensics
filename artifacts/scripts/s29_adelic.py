# s29: adelic sweep — splitting of d = -3 (roots of x^2+x+1) at each prime place of N, plus n2 mod 3
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
primes = [7, 803819, 347010047, 3004036748305099236745956160048833184766710530397903925685263]
p2 = 2**256 - 2**32 - 977
n2 = 115792089237316195423570985008687907852837564279074904382605163141518161494337
print("n2 mod 3 =", n2 % 3, "(scalar place; sqrt(-3) exists there per s25)")
print("p2 mod 3 =", p2 % 3)
for p in primes:
    leg = pow((-3) % p, (p - 1)//2, p)
    status = "SPLIT (sqrt(-3) in F_p)" if leg == 1 else ("INERT" if leg == p-1 else "ramified/zero")
    print(f"place p = {p}: p mod 3 = {p % 3}, Legendre(-3/p) = {leg if leg != p-1 else -1} -> {status}")
print("place p = 7 additionally carries v_7(N) = 2 -> j(reduction) = 1728 (d = -4 Heegner case, s17)")
print("Adelic reading: N's own prime places split d=-3 at 7 only (among the tested places), i.e. the CM place of secp256k1 (p2 = 1 mod 3) is mirrored at exactly one place of N.")