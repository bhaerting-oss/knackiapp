import json,io,os,sys
d=os.path.dirname(os.path.abspath(__file__))
rows=[]
for ln in io.open(os.path.join(d,'sentences.txt'),encoding='utf-8'):
    ln=ln.strip()
    if not ln or ln.startswith('#'): continue
    p=[x.strip() for x in ln.split('|',2)]
    if len(p)<3: print('skip',ln); continue
    tag,prio,text=p
    prio='pin' if prio.lower()=='pin' else int(prio or 0)
    rows.append({'tag':tag,'prio':prio,'text':text})
t=io.open(os.path.join(d,'template.html'),encoding='utf-8').read()
out=t.replace('/*SENTENCES*/[]',json.dumps(rows,ensure_ascii=False))
io.open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(out)
print(len(rows),'Saetze ->',os.path.join(d,'index.html'),len(out),'bytes')
