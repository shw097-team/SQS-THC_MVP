# -*- coding: utf-8 -*-
import pathlib, subprocess, json, re, shutil, sys, os
base=pathlib.Path(r'C:\Projects\Agent_Workspace\FHS-5_Workspace\SST_PLP_PH01_W0_B1-MP_CODEX_FINAL_20261203')
cand=base/'SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r4_CODEX_FINAL.md'
oracle=base/'a5_file_oracle.py'
work=pathlib.Path(r'C:\Projects\Agent_Workspace\FHS-5_Workspace\work\a5_neg')
work.mkdir(parents=True,exist_ok=True)
t=cand.read_text(encoding='utf-8')
variants={}
# each mutation is a unique, meaningful defect
variants['delete_B4_FIT']=re.sub(r'#### `B4\.FIT`.*?(?=#### `B4\.AUTH`)','',t,flags=re.S)
variants['denominator_2166']=t.replace('2,165 Unit／4,447 Case','2,166 Unit／4,447 Case',1)
variants['fin_allow']=t.replace('`FIN_ORDER=DENY`','`FIN_ORDER=ALLOW`',1)
variants['w0_complete']=t.replace('W0_PARTIAL','W0_COMPLETE')
variants['edges_16']=t.replace('17 邊（15 requires＋2 observes）','16 邊（16 requires＋0 observes）',1)
variants['thin_b4']=re.sub(r'(\| r3 受影合同 \| \*\*r3 真 JOIN：\*\* ).*?( \|\n)',r'\1略\2',t,count=1,flags=re.S)
variants['wrong_fuo']=t.replace('PH01_LIVE_READ_QUALIFIED','WRONG_LIVE_KEY')
variants['drop_a6']=t.replace('A6-B1MP-R4-20261203-01','A6-MISSING',1)
results=[]
for name,text in variants.items():
    p=work/(name+'.md'); p.write_text(text,encoding='utf-8')
    env=dict(os.environ); env['PYTHONIOENCODING']='utf-8'; env['PYTHONUTF8']='1'
    r=subprocess.run([sys.executable,'-X','utf8',str(oracle),str(p)],capture_output=True,text=True,encoding='utf-8',errors='replace',env=env)
    try:
        j=json.loads(r.stdout)
        results.append({'variant':name,'exit':r.returncode,'verdict':j.get('verdict'),'failed':j.get('checks_failed'),'failed_ids':[x['id'] for x in j.get('failed',[])]})
    except Exception as e:
        results.append({'variant':name,'exit':r.returncode,'parse_error':str(e),'stdout':r.stdout[:500],'stderr':r.stderr[:500]})
out={'schema':'SST.PH01.W0.B1MP.A5_NEG/1','candidate':str(cand),'results':results,
     'all_rejected':all(x.get('verdict')=='FAIL' for x in results)}
print(json.dumps(out,ensure_ascii=False,indent=1))
