import math, random, time
from sympy import isprime
c1 = 7344966677129184638519880103765164295011527909837875770095752471205629231   # cofactor of N-1
c2 = 6968493503929419913327584823497499729992267653766755864703879211479882451   # cofactor of N+1
def rho(n, seed=7, steps=400000):
    rnd = random.Random(seed)
    x = rnd.randrange(2,n); y=x; c=rnd.randrange(1,n); d=1; k=0
    while d==1 and k<steps:
        x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n
        d=math.gcd(abs(x-y),n); k+=1
    return d if 1<d<n else None
for name,c in (("N-1 cofactor",c1),("N+1 cofactor",c2)):
    t0=time.time()
    f=rho(c)
    if f:
        rest=c//f
        print(name, "-> rho factor:", f, "bits:", f.bit_length(), "| cofactor bits:", rest.bit_length(), "| rest prime (BPSW)?", isprime(rest), f"[{time.time()-t0:.1f}s]")
    else:
        print(name, "-> rho found nothing in budget", f"[{time.time()-t0:.1f}s]")