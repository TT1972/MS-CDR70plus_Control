import json,sys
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
    r[key]=[e['name'],[[p['name'],p['max'],p.get('default',0),enc(p['values'])] for p in e['parameters']]]
s=json.dumps(r,separators=(',',':'),ensure_ascii=False)
open(sys.argv[2],'w').write(s); print(len(s))
