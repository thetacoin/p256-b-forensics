# s47: the Simultaneous-comparison paper's headline inequality (L96-98), instantiated on session data.
#   (a) scalar equality: sum_p log(1/|c|_p^lambda) = lambda*log c  (product formula, L102-103/243-244)
#   (b) strict matrix case: T = diag(7^2, 803819), q = 2 -- the split prime of N inside a rank-2 Smith stack
import math
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
facs = {7: 2, 803819: 1, 347010047: 1,
        3004036748305099236745956160048833184766710530397903925685263: 1}

# (a) scalar: q = 1, d1 = N, |N|_p = p^-v_p
for lam in (0.5, 1.0, 2.0):
    lhs = sum(math.log(1.0 / math.pow(p, -lam * v)) for p, v in facs.items())
    rhs = lam * math.log(N)
    print(f"(a) lambda = {lam}: lhs = {lhs:.12f}; rhs = {rhs:.12f}; EQUALITY holds: {abs(lhs - rhs) < 1e-9}")

# (b) matrix diag(7^2, 803819): Smith factors d1 = 49, d2 = 803819, q = 2.
# Denominator at prime p: sum over ALL Smith factors j of |d_j|_p^lambda (unit factors give p^0 = 1).
entries = (49, 803819)
primes_b = (7, 803819)
def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
normF = math.hypot(49.0, 803819.0)
for lam in (0.5, 1.0, 2.0, 10.0):
    lhs = sum(math.log(2.0 / sum(math.pow(p, -lam * vp(e, p)) for e in entries)) for p in primes_b)
    rhs = lam * math.log(normF)
    print(f"(b) lambda = {lam:5}: lhs = {lhs:.6f}; rhs = {rhs:.6f}; holds (lhs <= rhs): {lhs <= rhs}; slack = {rhs - lhs:.6f}")
lam = 1e6
lhs = sum(math.log(2.0 / sum(math.pow(p, -lam * vp(e, p)) for e in entries)) for p in primes_b)
print(f"(b) lambda -> inf: lhs = {lhs:.6f}; predicted limit log(2)+log(2) = {2 * math.log(2):.6f} (denominator -> rank mod p)")
print("reading: the scalar case of the comparison IS the product formula (exact, computed);")
print("a rank-2 Smith stack built from N's split place 7^2 satisfies the strict inequality,")
print("with the lambda->inf denominator landing on the rank modulo p, as the paper states.")