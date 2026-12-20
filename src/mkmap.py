import json,sys,html,re
NOTES={'\U0001D15E':'1/2','\U0001D15F':'1/4','\U0001D160':'1/8','\U0001D161':'1/16','\U0001D162':'1/32'}
def txt(s):
    s=html.unescape(s)
    for k,v in NOTES.items():
        if k in s:
            s=re.sub(' 3$','T',s.replace(k,v))
    return s

d=json.load(open(sys.argv[1]))
def enc(vals):
    try:
        nums=[float(v) for v in vals]
        if len(nums)>1:
            st=nums[1]-nums[0]
            if all(abs(nums[i]-(nums[0]+i*st))<1e-9 for i in range(len(nums))) and all(str(v)==(str(int(n)) if n==int(n) else v) for v,n in zip(vals,nums)) :
                return [nums[0],st]
    except: pass
    return vals
r={}
for key,e in d.items():
    r[key]=[txt(e['name']),[[txt(p['name']),p['max'],p.get('default',0),enc([txt(v) for v in p['values']])] for p in e['parameters']]]
s=json.dumps(r,separators=(',',':'),ensure_ascii=False)
open(sys.argv[2],'w').write(s); print(len(s))
