import json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
def n(s):return[x for x in W(s)if x[0].isupper()and x!='I']
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(I+'/'+f,encoding='utf-8'));a,b,h,m=d['name'],d['mood'],d['history'],d['message']
  q={x.lower()for x in W(m)if len(x)>2};r=[]
  for t in h:
   if t[:6]=='user: 'and q&{x.lower()for x in W(t[6:])}:r+=n(t[6:])
  r=[x for x in dict.fromkeys(r)if x not in set(W(a))]
  L=None
  for t in h[::-1]:
   if t[:11]=='companion: ':L=[x.lower()for x in W(t[11:])];break
  s=a+', '+M[b]+''.join(' '+x for x in r)
  while L and[x.lower()for x in W(s)]==L:s+=' '+M[b]
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':s+'!','remember':list(dict.fromkeys(n(m)))})+'\n')
