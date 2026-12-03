import os
I,O=[os.getenv(f'MAKEFUN_{x.upper()}_DIR','/'+x)for x in('input','output')]
f,=os.listdir(I)
t,v=zip(*[p for p in zip(*eval(open(I+'/'+f).read()).values())if p[1]>.15]);n=len(v)
s=[sorted(c)[n>>3]for c in zip(*[iter(v)]*(n>>2))]
b,q,w=max(s),*s[::3]
k=(t[-1]-t[0]>=14)*(1+(b>1.13*q)*(1+(w>.8*b)*(1+(w<1.4*s[2]))))
i=s.index(b)*n>>2
while i>1 and max(v[i-2:i])>1.2*q:i-=1
open(O+'/'+f[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%('insufficient_data no_change spike_recovery sustained_rise step_stable'.split()[k],(t[i],'null')[k<2]))
