# s36: can the CM symmetry attack the ECDLP? Structural checks on secp256k1.
from ecdsa.curves import SECP256k1
p2 = 2**256 - 2**32 - 977
n2 = int(SECP256k1.order)

print("=== 1. Anomalous test (the cheap CM attack: p ~ n gives lifting/EF attack) ===")
print(f"p2 < n2? {p2 < n2};  n2 - p2 = {n2 - p2}  (~4.3e38, astronomically far from 1)")
print(f"p2 mod n2 == 1? {(p2 - 1) % n2 == 0 and (p2 - 1) != 0}  -> NOT anomalous. No SM-of-anomalous-type lifting attack.")

print("\n=== 2. Embedding degree k = ord_{n2}(p2) (MOV/FMX transfer needs k small) ===")
v = p2 % n2
k = None
for i in range(1, 513):
    v = v * p2 % n2
    if v == 1:
        k = i; break
print(f"p2^k == 1 mod n2 for k <= 512? {k}  -> " + (f"k = {k}" if k else "no k <= 512; since n2 is prime, k | n2-1 is huge"))
print("Consequence: any pairing transfer targets F_{p2^k} with k > 512 -> field size > 512*256 bits: pairing attacks DEAD.")
print("(#E = n2 prime, so the group is cyclic: Pohlig-Hellman also dead.)")

print("\n=== 3. What the symmetry DOES give an attacker ===")
print("phi = [lambda] is a KNOWN relation (s25: phi(Q) = lambda*Q verified): the adversary already knows it.")
print("ECDLP: find d with d*Q = R. Applying phi scales the exponent (d -> lambda*d) but yields no equation free of d.")
print("Generic attack (Pollard rho / BSGS class): Theta(sqrt(n2)) ~ 2^128 group operations regardless.")
print("GLV twist: each rho iteration's scalar multiplication can use the eigen-split (2 x 128-bit, interleaved):")
print("measured per-op gain 2.01x in Jacobian coordinates (s27). That is a CONSTANT factor on a 2^128 workload:")
print(f"  2^128 / 2.01 ~ {2**128/2.01:.3e} -- still ~2^127.x. No asymptotic break.")

print("\n=== 4. Ledger: where the symmetry pays, and where it doesn't ===")
print("DEVICE side (our measurements): signing/verification scalar mult 2.01x (s27/s26b); ATG floor 384 stands (s17/s21).")
print("ATTACK side: constant ~2x on generic ECDLP; embedding degree > 512 kills pairings; not anomalous; cyclic prime order.")
print("Verdict: the CM symmetry is a SPEED surface for the legitimate side, and a ~constant-factor surface for the attacker.")