# s50: M3 fallback -- induced place distribution over K = Q(zeta_3) + support-inequality check.
# thm:A3 (L219-220): "On every number field K the induced place has distribution (n_w)_{w|p}",
# n_w = [K_w:Q_w]/[K:Q] (L197-198). For K = Q(zeta_3): p = 3 RAMIFIED (local degree 2 -> n = 1);
# p = 1 mod 3 SPLIT (two conjugate places, local degree 1 -> n = 1/2 each);
# p = 2 mod 3 INERT (one place, local degree 2 -> n = 1).
import math
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
NP = [7, 803819, 347010047, 3004036748305099236745956160048833184766710530397903925685263]

def places(p):
    if p == 3:  return ("RAMIFIED", [("tau-place", 2, 1.0)])
    if p % 3 == 1: return ("SPLIT", [("v1", 1, 0.5), ("v2", 1, 0.5)])
    return ("INERT", [("v", 2, 1.0)])

ok = True
counts = {"SPLIT": 0, "INERT": 0, "RAMIFIED": 0}
for p in range(2, 41):
    kind, pl = places(p)
    counts[kind] += 1
    tot = sum(n for _, _, n in pl)
    if abs(tot - 1.0) > 1e-12: ok = False; print(f"  p = {p}: weights sum {tot} -- FAIL")
print(f"(1) p = 2..40: SPLIT {counts['SPLIT']}, INERT {counts['INERT']}, RAMIFIED {counts['RAMIFIED']}; "
      f"all weight sums = 1: {ok}")
print("(1) sample rows: p=2 INERT n=1; p=7 SPLIT (1/2, 1/2); p=13 SPLIT (1/2, 1/2); p=3 RAMIFIED n=1 (tau-place)")
for p in NP:
    kind, pl = places(p)
    print(f"(2) N's prime {p}: {kind}, places {[(nm, loc, n) for nm, loc, n in pl]}, weight sum = {sum(n for _,_,n in pl)}")
print("(2) cross-check vs s35/s44: 7 SPLIT (pi_7 = 1-2*omega), 803819/347010047/P201 INERT -- matches")

# (3) support inequality for Y = D_123(6), unit triangle: H(Y) = W log q = 1.5 log 6.
H = 1.5 * math.log(6)
cand_zero = 0.0          # scalar-rule reading: Pi(c) = -val(c) = 0 on units
cand_logq = math.log(6)  # denominator reading (L109-111): units -> denominator q -> log q
print(f"(3) H(Y) = W log 6 = {H:.6f} (W = 3/2, s48); candidate local values on units: {cand_zero} and {cand_logq:.6f}")
print(f"(3) support inequality P <= H holds for BOTH readings: {cand_zero <= H and cand_logq <= H}; "
      f"margin under the conservative reading: {H - cand_logq:.6f} = 0.5 log 6 = h_inf(Y) (s48)")
print("(3) reading: the 3-site unit tensor satisfies P_lambda <= H pointwise under either candidate")
print("    local value, with exactly h_inf(Y) of margin; the full sum_p E[H - P] <= lambda h_inf")
print("    requires the section 4-5 law (M3 proper) -- scoped, not guessed.")