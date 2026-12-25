import math
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
s = str(N)
print("N =", N)
print("len(str(N)) =", len(s))
print("bit_length =", N.bit_length())
print("hex(N) =", hex(N))
print("ceil(log2(N)) =", math.ceil(math.log2(N)))
print("log10(N) =", math.log10(N))
print("exact log2 via bit_length: bits =", N.bit_length(), " => N in [2^%d, 2^%d)" % (N.bit_length()-1, N.bit_length()))
print("N >= 2^262?", N >= 2**262, " N >= 2^256?", N >= 2**256)
print("N / 2^256 =", N / 2**256)