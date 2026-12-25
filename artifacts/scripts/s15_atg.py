# ATG bridge: local-global check on N's factorization weights (Tier A bookkeeping + mini local-global principle)
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
factors = [7, 7, 803819, 347010047, 3004036748305099236745956160048833184766710530397903925685263]

def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

P201 = factors[-1]
primes = [2,3,5,7,11,13,97,803819,347010047,P201]
print("p-adic valuations of N:", [(p, vp(N, p)) for p in primes])
print("product check:", __import__('math').prod(factors) == N)

# Criterion (hexagonmath 2612.04054, as quoted): D(a) restricts to D(b) over Z
# iff for EVERY prime p, each b_i can be assigned a distinct a_j with v_p(b_i) <= v_p(a_j).
# (a_j single-weight assignment reading: b_i | a_j locally at p)
def local_check(a_list, b_list, ps):
    report = {}
    for p in ps:
        ok = True
        for b in b_list:
            # can some a_j with v_p(a_j) >= v_p(b) serve b? (distinctness ignored when |a|>|b| per p)
            if not any(vp(a, p) >= vp(b, p) for a in a_list):
                ok = False
        report[p] = ok
    return report

# Test 1: full factor weights -> N  (should pass everywhere)
print("D(factors) -> D(N):", local_check(factors, [N], primes))
# Test 2: three small weights -> P201 (should FAIL at p = P201: v_{P201}(P201)=1 > 0 for all small a)
print("D(7,803819,347010047) -> D(P201):", local_check([7,803819,347010047], [P201], primes))
# Test 3: factors -> 803819*347010047 (should pass)
print("D(factors) -> D(803819*347010047):", local_check(factors, [803819*347010047], primes))
print("P201 | 7*803819*347010047 ?", P201 % (7*803819*347010047) == 0, "| P201 prime-per-BPSW (earlier s8)")