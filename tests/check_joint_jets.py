from itertools import product
from random import Random
r=Random(1993)
def rank(M,q=1009):
 M=[list(row) for row in M]
 pos=0
 if not M:return 0
 for i in range(len(M[0])):
  p=next((j for j in range(pos,len(M)) if M[j][i]%q),None)
  if p is None:continue
  M[pos],M[p]=M[p],M[pos]
  x=pow(M[pos][i],-1,q)
  M[pos]=[v*x%q for v in M[pos]]
  for t in range(pos+1,len(M)):
   b=M[t][i]
   if b%q:M[t]=[(u-b*v)%q for u,v in zip(M[t],M[pos])]
  pos+=1
 return pos
def jets(n,d):
 return [(True,j,[r.randrange(1009) for _ in range(n+1)]) for j in range(d)]+[(False,j,[int(u==j) for u in range(n+1)]) for j in range(n+1)]
def check(n,d1,d2):
 A=jets(n,d1);B=jets(n,d2)
 P=[(i,j) for i in range(n+1) for j in range(n+1)]
 split=[]
 for (isx,i,a),(isz,j,b) in product(A,B):
  first=(n+1 if isx else i)+(0 if isz else j)
  second=(0 if isx else i)+(n+1 if isz else j)
  v= [int(isx and isz and k==i*d2+j) for k in range(d1*d2)]
  t= [a[x]*b[y]%1009 for x,y in P]
  split.append((min(first,second),v+t))
 for c in range(-1,2*n+3):
  image=[row for t,row in split if t>=c]
  target=[v for t,v in split if any(v[:d1*d2]) and c<=n+1]
  for k,(i,j) in enumerate(P):
   if i+j>=c:target.append([int(b==d1*d2+k) for b in range(d1*d2+len(P))])
  assert rank(image)==rank(image+target)==rank(target)
  high=[[v[d1*d2+k] for k,(i,j) in enumerate(P) if i+j>n] for v in image]
  assert rank(image)-rank(high)==(int(c<=n+1)*d1*d2+sum(1 for i,j in P if n>=i+j>=c))
 return 2*n+4
print(sum(check(n,d1,d2) for n in range(6) for d1,d2 in product(range(1,4),repeat=2)),'joint jet filtration ranks and all total-degree restrictions pass')
