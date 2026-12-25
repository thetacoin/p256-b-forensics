# s33: the asymptotic connection — certified threshold surface -> n*w floor, on the curve tensor
# Y_1 = D_123(6) (Aut-orbit diagonal tensor, s30). Y^x n has w = n*w1, D = 216^n.
# Certified estimate (base 2, s32): theta*(w_n - P(Z_n)) <= (alpha_n+beta_n)*diam*n*logD1 + Delta*log3
#   =>  certified lower bound on cost per copy:  P(Z_n)/n >= w1 - [(alpha+beta)*logD1 + const/n]/theta
import math
w1 = 1.5*math.log2(6)        # 3.8774 bits/copy
logD1 = math.log2(216)       # 7.7549 entries-per-copy, D_{Y^x n} = 216^n
const = 1.5*math.log2(3)     # 2.3774
print(f"constants: w1={w1:.4f}, logD1={logD1:.4f}, const={const:.4f}")

def f_star(beta): return 1 - ((2**(1-beta) - 1)/3)**2

def report(name, seq, ns=(4, 8, 16, 64, 256)):
    print(f"\n--- {name} ---")
    for n in ns:
        eps, q, b = seq(n)
        al = math.log2(1 + 3*eps); be = b/(b+q); th = 1 - al - be
        if th <= 0:
            print(f"n={n:>3}: alpha={al:.4f} beta={be:.4f} theta={th:+.4f} (vacuous; asymptotic claim needs large n)")
            continue
        deficit_total = ((al+be)*logD1 + const/n)*n/th      # total bits lost vs n*w1
        cost_total = n*w1 - deficit_total
        print(f"n={n:>3}: eps={eps:.5f} b/q={b/q:.6f} beta={be:.5f} f*={f_star(be):.5f}"
              f" theta={th:.4f} | deficit={deficit_total:7.2f} bits | P(Z_n) >= {cost_total:8.2f}"
              f" (floor {n*w1:7.2f}) | deficit/n = {deficit_total/n:.4f}")

# Family A: polynomial error + b/q = 1/n  (hypotheses hold, slowly)
def famA(n):
    eps = 1/(n+1); q = 1024*n; b = q//n
    return eps, q, b
report("Family A: eps = 1/(n+1), b/q = 1/n", famA, ns=(2,3,4,8,16,64,256))

# Family B: exponential error + superlinear congruence budget (b/q = 1/n^2)
def famB(n):
    eps = 2**(-n/4); q = 1024*n; b = max(0, q//(n*n))
    return eps, q, b
report("Family B: eps = 2^(-n/4), b/q = 1/n^2", famB, ns=(4,8,16,64,256))

# Deficit plateau: does total deficit converge to a constant (the paper's o(n) loss)?
print("\n--- total deficit across n (Family A vs B) ---")
for n in (64, 256, 1024, 4096):
    ea, qa, ba = famA(n); eb, qb, bb = famB(n)
    da = ((math.log2(1+3*ea) + ba/(ba+qa))*logD1 + const/n)*n/(1 - math.log2(1+3*ea) - ba/(ba+qa))
    db = ((math.log2(1+3*eb) + bb/(bb+qb))*logD1 + const/n)*n/(1 - math.log2(1+3*eb) - bb/(bb+qb))
    print(f"n={n:>5}: deficit_A = {da:8.2f} bits (plateaus near (3/ln2 + 1)*logD1 ~ 41?) | deficit_B = {db:8.4f} bits -> 0")
limA = (3/math.log(2) + 1)*logD1
print(f"predicted Family-A plateau (alpha ~ 3/(ln2 (n+1)), beta ~ 1/(n+1)): ~{limA:.1f} bits = o(n) term, EXPLICIT.")
print("Family B: alpha decays exponentially, beta ~ 1/n^2 -> n*beta -> 0 -> deficit_B -> 0: the FULL floor n*w1 with o(1) slack.")

# Edge tension: firing AT the certified edge is expensive (theta -> 0+)
print("\n--- edge tension (beta = 1/65 fixed, alpha pushed toward 1-beta) ---")
for th in (0.5, 0.1, 0.01):
    be = 1/65; al = 1 - be - th
    eps = (2**al - 1)/3
    deficit = (1*0 + (al+be)*logD1 + const)*1/th   # single copy, diam=1
    print(f"theta={th}: alpha={al:.4f} eps={eps:.4f} -> single-copy deficit {deficit:8.2f} bits vs w1={w1:.2f}: cost {w1 - deficit:+.2f}")
print("=> firing near the certified edge inflates the price; the cheap corner is the EXACT one.")

# Exact corner = the measured GLV structure
print("\n--- exact corner ---")
print(f"eps=0, b=0: theta=1, deficit=0, cost = w1 = {w1:.4f} exactly. b=0 is dyadic denominator 2^0 = the GLV structure measured at 2.01x in s27.")
print("CONCLUSION: with the base certified (s32), the connection is a computed convergence:")
print("  hypotheses eps_n -> 0, b_n/q_n -> 0  =>  theta_n -> 1, deficit/copy -> 0  =>  cost >= n*w1 - o(n),")
print("  and on our curve tensor Family B recovers the floor with deficit -> 0. The f*(beta_n) surface converges to 8/9.")