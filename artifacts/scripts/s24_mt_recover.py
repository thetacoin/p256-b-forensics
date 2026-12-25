# s24: global RNG probe — full MT19937 state recovery vs os.urandom control
import random, os
M32 = 0xFFFFFFFF
def temper(y):
    y ^= (y >> 11)
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= (y >> 18)
    return y & M32
def untemper(z):
    y = z
    y ^= y >> 18
    y ^= (y << 15) & 0xEFC60000
    for sh in (7, 14, 21, 28):
        y ^= (y << sh) & 0x9D2C5680
    y ^= y >> 11
    return y & M32
# roundtrip check
rnd = random.Random(1)
ok = all(untemper(temper(w)) == w for w in (rnd.getrandbits(32) for _ in range(1000)))
print("untemper(temper(w)) == w on 1000 random words:", ok)

def recover_and_predict(gen_words, next_word):
    mt = [untemper(w) for w in gen_words]
    # in-place twist exactly as CPython does at index 624
    for i in range(624):
        x = (mt[i] & 0x80000000) | (mt[(i + 1) % 624] & 0x7FFFFFFF)
        mt[i] = mt[(i + 397) % 624] ^ (x >> 1) ^ (0x9908B0DF if x & 1 else 0)
    predicted = temper(mt[0])
    return predicted == next_word

# MT family: recover state from 624 outputs, predict the 625th
for label, r in (("MT fixed seed 12345", random.Random(12345)),
                 ("MT default seed", random.Random()),
                 ("MT 15-bit clock seed", random.Random(32001))):
    words = [r.getrandbits(32) for _ in range(624)]
    nxt = r.getrandbits(32)
    print(f"{label:26s}: state recovery predicts next output? {recover_and_predict(words, nxt)}")

# os.urandom control
words = [int.from_bytes(os.urandom(4), "big") for _ in range(624)]
nxt = int.from_bytes(os.urandom(4), "big")
print(f"{'os.urandom (CNG)':26s}: state recovery predicts next output? {recover_and_predict(words, nxt)}  (expect False)")

# SHA-256 counter DRBG control
import hashlib
h = [int.from_bytes(hashlib.sha256((i+1).to_bytes(8,'big')).digest()[:4], "big") for i in range(624)]
nxt = int.from_bytes(hashlib.sha256((625).to_bytes(8,'big')).digest()[:4], "big")
print(f"{'SHA-256 counter DRBG':26s}: state recovery predicts next output? {recover_and_predict(h, nxt)}  (expect False)")
print("=> MT-family sources are GLOBALLY recoverable (state theft => full prediction); urandom/DRBG are not. Both passed the local alpha/beta probes earlier (s23).")