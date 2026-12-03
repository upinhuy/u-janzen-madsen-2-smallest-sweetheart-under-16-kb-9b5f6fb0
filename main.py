import json,os,re,sys
M={'happy':'yay glad','sad':'hug sorry','tired':'nap rest','anxious':'calm safe','angry':'vent rant','excited':'hype eager','lonely':'alone visit','bored':'game quest'}
W=re.compile(r'[^\W_]+').findall
def n(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
a=sys.argv[1:]
d=a[0]if a else os.environ.get('MAKEFUN_INPUT_DIR')or'/input'
o=a[1]if len(a)>1 else os.environ.get('MAKEFUN_OUTPUT_DIR')or'/output'
try:f=sorted(x for x in os.listdir(d)if x.endswith('.in'))
except:f=[]
if f:
 c=f[0][:-3];q=json.load(open(d+'/'+f[0],encoding='utf-8'))
 def w(t):
  os.makedirs(o,exist_ok=True);open(o+'/'+c+'.out','w',encoding='utf-8').write(t)
else:q=json.load(sys.stdin);w=sys.stdout.write
g=q['name'];m=q['mood'];h=q['history'];s=q['message']
v={x.lower()for x in W(s)if len(x)>2}
r=[]
for l in h:
 if l[:6]=='user: 'and any(len(x)>2 and x.lower()in v for x in W(l[6:])):
  r+=[x for x in n(l[6:])if x not in r]
e=[]
for x in n(s):
 if x not in e:e.append(x)
t=M[m].split()[len(s)%2]
if r:k=['I remember %s.','I still remember %s.'][len(h)%2]%(', '.join(r))
else:k=['tell me more.','tell me everything.'][len(h)%2]
p='Oh %s, %s! %s'%(g,t,k)
if len(p)>400:p='Oh %s, %s! %s'%(g,t,' '.join(r))
w(json.dumps({'reply':p,'remember':['mentioned '+x for x in e]})+'\n')
