import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
A=lambda s:[x.lower()for x in W(s)]
f=next(x for x in os.listdir('/input')if x.endswith('.in'))
c=json.load(open('/input/'+f))
n,m,h,g=c['name'],c['mood'],c['history'],c['message']
U=[x[6:]for x in h if x[0]=='u']
C=[x[11:]for x in h if x[0]=='c']
w={x.lower()for x in W(g)if len(x)>2}
r=[]
for l in U:
 if any(len(x)>2 and x.lower()in w for x in W(l)):r+=N(l)
R=f'Oh {n}, {M[m]}!'
if r:R+=' '+' '.join(r)
L=C[-1]if C else''
while A(R)==A(L):R+=' again'
o=[' '.join(N(g))]if N(g)else[]
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':R,'remember':o})+'\n')
