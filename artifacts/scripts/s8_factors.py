from sympy import isprime, factorint
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
F = {7: 2, 803819: 1, 347010047: 1, 3004036748305099236745956160048833184766710530397903925685263: 1}
prod = 1
for p, e in F.items(): prod *= p**e
print("product of claimed factors == N?", prod == N)
for p in F: print(f"factor {p}: prime?", isprime(p), " bits:", p.bit_length())
print("N mod 7 =", N % 7, " N mod 49 =", N % 49)
print("number of divisors:", __import__('math').prod(e+1 for e in F.values()))