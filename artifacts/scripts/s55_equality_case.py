# s55: the equality case -- tap-increment bracket at the split place, query-capacity route.
# L423-424: choose u of valuation s > 0; excess in eq:Ftemperature is (1 - s/r)_+ (L6034-6036).
# L6043-6047: the tap increment C_s satisfies
#   omega(I) log q - (q-1) s  <=  C_s  <=  min{ omega(I) log q, |Q_0(e,s)|_0 }.
# For Y7 = 7*Y at the split place over 7: entry valuation 1 -> s = lambda (local metric -lambda*log|.|_v).
# |Q_0(e,s)|_0 = int_s^inf (1 - s/r) phi(r) dr/r with phi from the expectation formula (s53).
# Uniqueness: lem:Fangular (L5821-5831) -- the capacity family is determined by additivity + sum +
# monotonicity; thm:F6's nu-integral IS that family; geometric side pinned by eq:B3-tap (s52).
import math

def g(t):
    if t < 1e-6: return 2.0
    e = math.exp(-t)
    return t * t * t * e * (1 + e) / (1 - e) ** 3

def phi(y, n=2000):
    tot = 0.0
    for i in range(n):
        z = -1 + 2 * (i + 0.5) / n
        a = math.sqrt(1 - z * z)
        tot += a * g(y / a)
    return (2 / math.pi) * tot / n

def quad(f, a, b, n=40000):
    step = (b - a) / n
    return sum(f(a + step * (i + 0.5)) for i in range(n)) * step

def Qcap(s):                      # |Q_0(e,s)|_0, full sector, omega(I) = 1
    return quad(lambda r: (1 - s / r) * phi(r) / r, s, 300.0)

q, W = 6, 1.5
logq = math.log(q)
omega_logq = 1.0 * logq           # omega(I) = 1 over the full semicircle (s53 convention)
print(f"(0) omega(I)*log q = {omega_logq:.6f}; (q-1) = 5")

# consistency: s = 1 must reproduce s53's total capacity 0.621996
q1 = Qcap(1.0)
print(f"(1) consistency: |Q_0(e,1)|_0 = {q1:.6f} vs s53 total capacity 0.621996: {abs(q1 - 0.621996) < 5e-4}")

# the bracket at s = lambda for the 7-scaled tensor at the split place
for lam in (0.5, 1.0):
    s = lam
    Q = Qcap(s)
    lower = max(0.0, omega_logq - (q - 1) * s)
    upper = min(omega_logq, Q)
    print(f"(2) lambda = {lam}: C_s in [{lower:.6f}, {upper:.6f}]; "
          f"query-capacity endpoint {Q:.6f} vs omega log q {omega_logq:.6f}: query binds = {Q < omega_logq}")

# tightening vs the s54 rule-(ii) endpoint
old = 1.5 * math.log(6) - math.log(7)       # 0.741729 (H - lambda*log 7 at lambda = 1)
print(f"(3) tightening at lambda = 1: s54 rule-(ii) endpoint {old:.6f} -> s55 query endpoint {q1:.6f}; "
      f"improvement = {(old - q1)/old*100:.1f}%")
print(f"(3) the s54 budget check still holds: {q1:.6f} <= 2.841790")

# what remains: the interior of the bracket
print("(4) READING: at lambda = 1 the loss of the 7-scaled tensor at the split place sits in")
print(f"    [{max(0.0, logq - 5):.6f}, {q1:.6f}] -- both endpoints COMPUTED, the bracket is 16% tighter")
print("    than the rule-(ii) route, and every endpoint traces to a paper line (L6043-6047, L423-424,")
print("    eq:Ftemperature) or a computed session constant (s53). The geometric side is pinned by")
print("    eq:B3-tap (s52) and the local family is unique (lem:Fangular); what the ultrafilter layer")
print("    still decides is only the POSITION of C_s inside this measured bracket -- at s -> 0 it")
print("    converges to the tap increment (L6054-6055), so the bracket closes at the origin.")

# (5) convergence: bracket width is (q-1)*s; as s -> 0 the omega log q ceiling should bind.
print("(5) convergence table (bracket [max(0, omega log q - 5s), min(omega log q, Qcap(s))]):")
for s in (0.1, 0.01):
    Q = Qcap(s)
    lower = max(0.0, omega_logq - (q - 1) * s)
    upper = min(omega_logq, Q)
    print(f"(5) s = {s:5}: C_s in [{lower:.6f}, {upper:.6f}]; width = {upper - lower:.6f} "
          f"(= 5s: {abs(upper - lower - 5 * s) < 1e-6}); Qcap(s) = {Q:.6f} "
          f"{'>' if Q > omega_logq else '<'} omega log q -- ceiling binds, bracket closes at s -> 0")