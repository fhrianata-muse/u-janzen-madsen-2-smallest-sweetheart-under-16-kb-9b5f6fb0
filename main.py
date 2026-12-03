import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=re.compile(r'[^\W_]+');w=W.findall
N=lambda s:[x for x in w(s) if x!='I'and x[0].isupper()]
def s(c):
 n=c['name'];m=c['mood'];h=c['history'];g=c['message']
 u=[x[6:]for x in h if x[0]=='u']
 k=[x[11:]for x in h if x[0]=='c']
 d={x.lower() for x in w(g) if len(x)>2}
 r=[]
 for l in u:
  if any(len(x)>2 and x.lower() in d for x in w(l)):r+=[y for y in N(l) if y not in r]
 p='%s %s '%(n,M[m])
 if r:p+=' '.join(r)+'.'
 else:p+='x.'
 if k and w(p.lower())==w(k[-1].lower()):p+=' again'
 v=list(dict.fromkeys(N(g)))
 b=[' '.join(v[i:i+2])for i in range(0,len(v),2)]
 return{'reply':p,'remember':b}
E=os.environ.get;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 c=json.load(open(I+'/'+f,encoding='utf-8'));open(O+'/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps(s(c))+'\n')
