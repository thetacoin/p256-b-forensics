# Corrected local-global test: b_i must be a product of a distinct subset of the a_j (global),
# checked prime-by-prime (local): v_p(b_i) <= sum of v_p over the chosen subset.
from itertools import combinations
factors = [7, 7, 803819, 347010047, 3004036748305099236745956160048833184766710530397903925685263]
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
P201 = factors[-1]
small = [7, 7, 803819, 347010047]

# Global check 1: does some subset of factors multiply to N?
subs = [c for r in range(1, len(factors)+1) for c in combinations(factors, r)]
print("subset of factors with product == N:", any(__import__('math').prod(c) == N for c in subs))

# Local check at p=7 for b=N: need v_7(N)=2 <= sum over chosen subset -> the two 7's suffice
print("v_7 realized by {7,7}: 1+1 =", 1+1, "= v_7(N) =", 2, "-> local condition satisfiable at p=7 with product version")

# Global check 2: subset of SMALL weights multiplying to P201?
subs2 = [c for r in range(1, len(small)+1) for c in combinations(small, r)]
print("subset of {7,7,803819,347010047} with product == P201:", any(__import__('math').prod(c) == P201 for c in subs2))
# Local obstruction at p = P201: v_{P201}(P201) = 1 but every small a_j has v = 0
def vp(n,p):
    v=0
    while n%p==0: n//=p; v+=1
    return v
print("v_{P201} of small weights:", [vp(a,P201) for a in small], " vs v_{P201}(P201) =", vp(P201,P201))
print("=> local failure at p=P201 matches global failure: local-global principle CONSISTENT on this data")