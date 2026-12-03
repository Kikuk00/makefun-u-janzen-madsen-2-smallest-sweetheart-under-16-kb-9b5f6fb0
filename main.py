import json,re,glob
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
Q=lambda s:[w.lower()for w in W(s)]
f=glob.glob('/input/*.in')[0]
c=json.load(open(f,encoding='utf-8'))
m={w.lower()for w in W(c['message'])if len(w)>2}
r={}
for h in c['history']:
 if h[:6]=='user: 'and any(len(w)>2 and w.lower()in m for w in W(h[6:])):
  for n in N(h[6:]):r[n]=1
p=f"{c['name']}, {M[c['mood']]}! "+("I'm thinking of "+" and ".join(r)+" and here for you."if r else"I'm here for you.")
L=[h[11:]for h in c['history']if h[:11]=='companion: ']
while L and Q(p)==Q(L[-1]):p+=' again'
n=N(c['message'])
open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':p,'remember':[' '.join(n)]if n else[]})+'\n')
