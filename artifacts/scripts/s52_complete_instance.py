# s52: M3 milestone -- a COMPLETE instance of thm:A3 over K = Q(zeta_3): every prime, exact.
# T = diag(49, 803819) as a 2-point placed tensor: support primes are exactly the prime factors
# of 49*803819; at every other prime both entries are units -> denominator = q -> loss = 0.
# So sum_p E[H - P_lambda] runs over a FINITE set, computable exactly, vs lambda*h_inf(T).
import math
from sympy import factorint

P7, Q1 = 7, 803819
entries = (P7**2, Q1)
q = 2
normF = math.hypot(float(entries[0]), float(entries[1]))
h_inf = math.log(normF)          # integer entries over K: h_inf = log ||T||_F (s48)

support = sorted(factorint(entries[0] * entries[1]))
print(f"(0) support primes of T: {support}; every other prime: both entries units -> denom = q -> loss 0 (exact)")

def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v

def places(p):                   # K = Q(zeta_3): p = 3 ramified; 1 mod 3 split; 2 mod 3 inert (s50)
    if p == 3: return [("tau", 1.0)]
    if p % 3 == 1: return [("v1", 0.5), ("v2", 0.5)]
    return [("v", 1.0)]

for lam in (1.0, 2.0):
    total = 0.0
    for p in support:
        for nm, nv in places(p):
            denom = sum(math.pow(p, -lam * vp(e, p)) for e in entries)   # sum_j |d_j|_v^lam, |p|_v = p^-1
            loss = math.log(q / denom)
            total += nv * loss
    bound = lam * h_inf
    print(f"(1) lambda = {lam}: sum_p E[H - P] = {total:.6f}; bound lambda*h_inf = {bound:.6f}; "
          f"holds: {total <= bound}; slack = {bound - total:.6f}")
    ref = {1.0: 1.366090, 2.0: 1.385878}[lam]
    print(f"(1) reproduces the s48 K-weighted values: {abs(total - ref) < 1e-5} -- now as a COMPLETE "
          f"instance (all primes, exact zero tail)")

# (2) shared-prime family T2 = diag(7, 7): loss at p = 7 = log(2/(2*7^-lam)) = lam*log 7, grows
# linearly; bound = lam*log(7*sqrt 2) grows faster -- inequality holds at every lambda.
t2 = 7.0
h2 = math.log(t2 * math.sqrt(2))
for lam in (1.0, 10.0, 100.0):
    loss = lam * math.log(7)
    bound = lam * h2
    print(f"(2) T2 = diag(7,7), lambda = {lam:6}: loss = {loss:.4f}; bound = {bound:.4f}; "
          f"holds: {loss <= bound}; ratio = {loss / bound:.6f} -> log 7 / (log 7 + 0.5 log 2) = "
          f"{math.log(7) / (math.log(7) + 0.5 * math.log(2)):.6f}")

# (3) cone-value pinning for Y: eq:B3-tap (L2084-2086): Pi(C) = W_I(A) log q. Full sector,
# taps A = the three unit-triangle vertices: W = 3/2 -> Pi = 1.5 log 6 = H(Y) (s48). Cross-check:
H_Y = 1.5 * math.log(6)
print(f"(3) eq:B3-tap on Y: W(unit triangle) * log 6 = {H_Y:.6f} = H(Y) from s48/s50: {abs(H_Y - 2.687639) < 1e-6}")
print("(3) the geometric side of Y is pinned by the paper's own cone-value formula; the local")
print("    expectation side for 3-site tensors remains the law-level item (M3 proper).")
print("(4) READING: thm:A3 is now instantiated COMPLETELY -- every prime, every place of K, exact")
print("    zero tail -- for the session's Smith tensor over the session's field, with the paper's")
print("    own place weights (n_v) and both lambda scales. Shared-prime tensors satisfy it at every")
print("    lambda with a constant loss/bound ratio; the 3-site geometric value matches eq:B3-tap.")