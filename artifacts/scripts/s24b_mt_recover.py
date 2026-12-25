# s24b: MT state recovery with bit-level untempering
import random, os, hashlib

def temper(y):
    y ^= (y >> 11)
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= (y >> 18)
    return y & 0xFFFFFFFF

def untemper(z):
    bits = [(z >> i) & 1 for i in range(32)]
    # undo D: y ^= y >> 18  (high -> low)
    for pos in range(31, -1, -1):
        if pos + 18 < 32: bits[pos] ^= bits[pos + 18]
    # undo C: y ^= (y << 15) & 0xEFC60000  (low -> high)
    m = 0xEFC60000
    for pos in range(32):
        if pos >= 15 and (m >> pos) & 1: bits[pos] ^= bits[pos - 15]
    # undo B: y ^= (y << 7) & 0x9D2C5680  (low -> high)
    m = 0x9D2C5680
    for pos in range(32):
        if pos >= 7 and (m >> pos) & 1: bits[pos] ^= bits[pos - 7]
    # undo A: y ^= y >> 11  (high -> low)
    for pos in range(31, -1, -1):
        if pos + 11 < 32: bits[pos] ^= bits[pos + 11]
    return sum(b << i for i, b in enumerate(bits))

rnd = random.Random(1)
words1000 = [rnd.getrandbits(32) for _ in range(1000)]
ok = all(untemper(temper(w)) == w for w in words1000)
print("untemper(temper(w)) == w on 1000 random words:", ok)

def recover_and_predict(gen_words, next_word):
    mt = [untemper(w) for w in gen_words]
    for i in range(624):
        x = (mt[i] & 0x80000000) | (mt[(i + 1) % 624] & 0x7FFFFFFF)
        mt[i] = mt[(i + 397) % 624] ^ (x >> 1) ^ (0x9908B0DF if x & 1 else 0)
    return temper(mt[0]) == next_word

for label, r in (("MT fixed seed 12345", random.Random(12345)),
                 ("MT default seed", random.Random()),
                 ("MT 15-bit clock seed", random.Random(32001))):
    words = [r.getrandbits(32) for _ in range(624)]
    nxt = r.getrandbits(32)
    print(f"{label:26s}: state recovery predicts next output? {recover_and_predict(words, nxt)}")

words = [int.from_bytes(os.urandom(4), "big") for _ in range(624)]
nxt = int.from_bytes(os.urandom(4), "big")
print(f"{'os.urandom (CNG)':26s}: state recovery predicts next output? {recover_and_predict(words, nxt)}  (expect False)")

h = [int.from_bytes(hashlib.sha256((i+1).to_bytes(8,'big')).digest()[:4], "big") for i in range(624)]
nxt = int.from_bytes(hashlib.sha256((625).to_bytes(8,'big')).digest()[:4], "big")
print(f"{'SHA-256 counter DRBG':26s}: state recovery predicts next output? {recover_and_predict(h, nxt)}  (expect False)")