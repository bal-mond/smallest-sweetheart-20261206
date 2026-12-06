import json,os,re
T='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
A=lambda s:W(s.lower())
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
n,m,h,g=c.values()
U=[x[6:]for x in h if x[0]=='u']
w={x for x in A(g)if len(x)>2}
r=[]
for l in U:
 if any(len(x)>2 and x in w for x in A(l)):r+=N(l)
R=f'{n}, {T[T.index(m)+1]}!'
if r:R+=' '+' '.join(r)
L=''
for x in h:
 if x[0]=='c':L=x[11:]
if A(R)==A(L):R+=' again'
o=[' '.join(N(g))]if N(g)else[]
json.dump({'reply':R,'remember':o},open('/output/'+f[:-3]+'.out','w'))
