from collections import Counter
from math import gcd,isqrt
def prime(k):
    return k>=2 and all(k%i for i in range(2,isqrt(k)+1))
exceptions=[]
for r in range(150):
    m=2*r+1
    profile=Counter(gcd(k,m) for k in range(r*r,(r+1)**2))
    expected={d:sum(gcd(j,m//d)==1 for j in range(1,m//d+1))
              for d in range(1,m+1) if m%d==0}
    assert profile==expected
    for k in range(r*r,(r+1)**2):
        if gcd(k,m)>1 and (k==r*r or prime(k)): exceptions.append(k)
assert exceptions==[3,5]
for j in range(1,501):
    r=3*j+1;k=r*r+2
    assert isqrt(k)==r and k%3==0 and (2*r+1)%3==0
print("150 complete shells; only excluded primes 3,5; 500 constructive witnesses checked.")
