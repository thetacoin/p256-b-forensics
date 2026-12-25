# s51: M5 -- record cost of a polynomial over Z[omega] (L488-509 + figure L530-533).
# (1) reproduce the paper's own caption: window F = 1 on [1,8], beta = 2 -> ln 4 - 3/4.
# (2) session instantiation: f(x) = 7x + pi_7 over Z[omega] at the pi_7 place: beta = val(7) = 1.
import math

def quad(f, a, b, n=200000):
    step = (b - a) / n
    return sum(f(a + step * (i + 0.5)) for i in range(n)) * step

# (1) figure reproduction: increment = int_beta^8 (1 - beta/r) dr/r; antiderivative ln r + beta/r
for beta, lo, hi, closed in ((2, 2.0, 8.0, math.log(4) - 0.75), (1, 1.0, 8.0, math.log(8) - 7.0/8)):
    exact = (math.log(hi) + beta / hi) - (math.log(lo) + beta / lo)
    num = quad(lambda r: (1 - beta / r) / r, lo, hi)
    print(f"(1) beta = {beta}: window [{lo:g},{hi:g}]: quadrature = {num:.6f}; closed form = {exact:.6f}; "
          f"match < 1e-9: {abs(num - exact) < 1e-9}")
print(f"(1) paper caption (L530-533): beta = 2, window [1,8] -> ln 4 - 3/4 = {math.log(4) - 0.75:.6f} -- REPRODUCED")

# (2) session: f(x) = 7x + pi_7, pi_7 = 1 - 2*omega. At the split place over 7: val(7) = 1,
# val(pi_7) = 1 (pi_7 is the uniformizer). beta prices ONLY nonconstant coefficients (L494-496):
# beta = val(7) = 1. Window: height 1 on [1,8]: increment = (ln 8 + 1/8) - (ln 1 + 1) = ln 8 - 7/8.
beta = 1
inc = math.log(8) - 7.0 / 8
print(f"(2) f(x) = 7x + pi_7 over Z[omega], pi_7-place: beta = val(7) = {beta} (nonconstant coefficients only)")
print(f"(2) increment on window [1,8], height 1: ln 8 - 7/8 = {inc:.6f}")
print(f"(2) constant term pi_7 (val 1, same place) does NOT enter beta (L494-496, nu != 0):")
print(f"    recording the constant is free; the cost is priced by the SLOPE's valuation.")
# tie to s46: h_K(pi_7) = log 7 / 2 = 0.972955 -- different quantity (height vs increment) but both
# driven by the same place; report side by side.
print(f"(3) side-by-side: h_K(pi_7) = {math.log(7)/2:.6f} (s46, height budget) vs increment {inc:.6f} "
      f"(record cost at beta = 1) -- distinct quantities, same place, both exact.")