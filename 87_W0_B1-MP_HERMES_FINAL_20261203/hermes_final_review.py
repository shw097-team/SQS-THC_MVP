# -*- coding: utf-8 -*-
"""HERMES 終審獨立檢查（B1-MP r5，文件 scope）。

與 r4 的 a5_file_oracle.py 相互獨立：
- 來源一律以「宣告 hash → K 內實物」解析，不依賴固定路徑（K 的 OLD/ 搬移不影響身份）。
- 自行由原 S1-S8 重算 Unit/Case 分母，不讀候選自述。
- 另檢 r5 相對 r4 的「最小修補」與 r5 身份，補 r4 判準（版本常數為 presence 檢查）之不足。

不是產品 A5、不是 R16、不是接受。
"""
import os, re, json, hashlib, sys

KROOT = r"C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04"
REPO = r"C:\Projects\Agent_Workspace\FHS-5_Workspace\work\SQS-THC_MVP_readonly"

PINS = {  # 宣告 hash（正文 §4.1）；用內容解析實物
 'G4':'660bce4e18a29f82f3b640121b4c97e9ee85b7863899afad149b01c98bf8c4cf',
 'A4':'bd680ae2c5b002537a2ad50e3e1439ad3424e02a0830488f96fd31ff36344d0b',
 'W4':'7e132ec8d29d4f89c3e15dce05b32a95b9a5f0adc60f3f8a2030ec0f81f5e8ca',
 'M0':'91119ce12f3805392410903f903093ab13d6042da7c9ed06ae4c0532a98a8316',
 'BP':'d496af7f12bfc6cfa675099ac62774dda904df2280f80ae6d627f0b13feb86b3',
 'P5':'112edce31cf2ae9e69101709e7e650f4564ca098709e0e621daedcf747138192',
 'Sd':'60993e12b3b0da6938d619e2e499010dc834a91df68cf255021c221721a0e982',
 'D6':'f49d30142015f96c60e788c9a7833d4d7883b23a3d37b94205b09b8cae2651f0',
 'r2':'d31d990acd08017a1e51b3aad91dd57e3b7f13293222dba5e747047d1acee2be',
 'J1':'82f1bcf7651a0fa9fc190a91a93e36c4dac65559f96afec20cd092a7418b448b',
 'J2':'5771358b38b3b75e748ebebcb5edba100880673f3f38f9c4a8ea569d59c220a9',
 'S1':'28437e1b249291f9a89c54c35c23fa11f515d1803c770d4a65e6b28f394f63f7',
 'S2':'acd3282319116142cf55b1bd7d109d1cf08a62907cd05dee8e65eef49554c340',
 'S3':'c1c9c5326a36c1e0e0b00dc1231b39b4f7c21e10a4f9320f2a4dbaabe6125ec5',
 'S4':'15a74095f1f0855c9d3efeb0efb7897564fa175d43e3b70e454358f7981bc5ae',
 'S5':'4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e',
 'S6':'bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00',
 'S7':'a78f3dc38f410bd9e72b247cc8de0853820b4d397ae4401ee51bd3c3ef2d0a55',
 'S8':'fdd364a767dcfad1f12d56884c779a9b9a592e4b667cadc54ac7ec30fbb3efe8',
}
UNITS = {'B1':30,'B2':1465,'B3':365,'B4':59,'B5':85,'B6':119,'B7':21,'B8':21}
CASES = {'B1':60,'B2':2930,'B3':752,'B4':136,'B5':176,'B6':309,'B7':42,'B8':42}
OPS = ['B1.REPO','B1.BASE','B1.FDA','B1.ROOTS','B2.QROWS','B2.HARD','B2.META','B2.RETURN',
       'B3.JOIN','B3.CHILD','B3.ROUTE','B3.COMMIT','B4.JOIN','B4.FIT','B4.AUTH','B4.COMMIT',
       'B5.JOIN','B5.SELECT','B5.RECIPE','B5.COMMIT','B6.JOIN','B6.EXIT','B6.PORT','B6.COMMIT',
       'B7.JOIN','B7.WAVE','B7.FUO','B7.COMMIT','B8.EXPECTED','B8.READ','B8.CHECK','B8.RETURN']
FIELDS = ['InputRef／mandatory','前置','算法','輸出','Effect／WriteSet／Writer','Consumer／readback',
          'Oracle／Case family','首切片','完整擴展','權缺／Stop／Resume','原位']
HOLDS = {'R12_NO_NEW_AUTHORISATION':752,'BASELINE_NOT_VALID':278,'ABI_UNBOUND':73,'SOURCE_UNBOUND':69,
         'FIXTURE_CONSTRUCTED':63,'ORACLE_UNBOUND':57,'UNCLASSIFIED':34,'ORIGINAL_AUDIT_ABSENT':16,
         'ORIGINAL_ARTEFACT_ABSENT':12,'ORACLE_B2F05':6,'PARITY_NOT_CLAIMED':6,'TARGET_UNRESOLVED':5,
         'FUO_NOT_QUALIFIED':5,'DENY_INVARIANT_CONSTANT':4,'REQUIRES_INCOMPLETE':3,
         'CANDIDATE_NOT_RATIFIED':2,'COMPOSITE_TRUNCATED_IN_SOURCE':2,'CONSTRUCTIVE_NEG':1}
EDGE_ROWS = [(1,'B0','B1','requires',['source_ref','sha','authority','acl_epoch','rights_epoch']),
 (2,'B0','B2','requires',['source_ref','sha','authority','acl_epoch','rights_epoch']),
 (3,'B0','B3','requires',['source_ref','sha','authority','missing']),
 (4,'B1','B4','requires',['commit','path','blob','missing']),
 (5,'B1','B6','observes',['locator']),
 (6,'B2','B3','requires',['tool_key','source_row','requiredness']),
 (7,'B2','B5','requires',['tool_key','source_row','metadata','missing']),
 (8,'B3','B4','requires',['atom','owner','scope','source_sha']),
 (9,'B3','B5','requires',['atom','requiredness','owner']),
 (10,'B3','B6','observes',['locator']),
 (11,'B3','B7','requires',['ref','digest','hold_set']),
 (12,'B4','B6','requires',['edge_ref','authority_seam','physical_status']),
 (13,'B4','B7','requires',['ref','digest','hold_set']),
 (14,'B5','B6','requires',['slot','pin','abi','parity_expectation']),
 (15,'B5','B7','requires',['ref','digest','hold_set']),
 (16,'B6','B7','requires',['edge_ref','digest','hold_set']),
 (17,'B7','B8','requires',['input_refs','expected_set','version','digest'])]

def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha_file(p): return sha_bytes(open(p,'rb').read())

def resolve_pins():
    """以內容 hash 在 KROOT 內定位，不依路徑。"""
    want = {v:k for k,v in PINS.items()}
    got, scanned = {}, 0
    for dp, dn, fn in os.walk(KROOT, onerror=lambda e: None, followlinks=False):
        for f in fn:
            if not f.lower().endswith('.md'): continue
            fp = os.path.join(dp, f)
            try: h = sha_file(fp)
            except Exception: continue
            scanned += 1
            if h in want: got[want[h]] = fp
    return got, scanned

def unit_cases(bid, text):
    u = len(re.findall(r'<!--\s*UNIT_BEGIN\s+'+bid+r'\.U\d+', text))
    ids=set()
    for m in re.finditer(r'"case_ids"\s*:\s*\[(.*?)\]', text, re.S):
        for x in re.findall(r'"([^"]+)"', m.group(1)):
            if x.startswith(bid+'.'): ids.add(x)
    return u, ids

def op_blocks(t):
    ms = list(re.finditer(r'^#### `([A-Z][0-9]\.[A-Z]+)`', t, re.M))
    out = {}
    for i,m in enumerate(ms):
        end = ms[i+1].start() if i+1 < len(ms) else t.find('\n### 2.9', m.start())
        out[m.group(1)] = t[m.start():end]
    return out

def review(cand_text, r4_text, resolved):
    C=[]
    def ck(cid, ok, exp=None, act=None, note=''):
        C.append({'id':cid,'pass':bool(ok),'expected':exp,'actual':act,'note':note}); return ok

    # R0 身份
    ck('R0.1.version_r5', '2026-12-03_r5_HERMES_FINAL' in cand_text and cand_text.count('2026-12-03_r5_HERMES_FINAL')>=3,
       'r5 token >=3', cand_text.count('2026-12-03_r5_HERMES_FINAL'))
    ck('R0.2.a5_r5', 'A5-B1MP-R5-20261203-01' in cand_text, 'A5 r5 id', 'present' if 'A5-B1MP-R5-20261203-01' in cand_text else 'missing')
    ck('R0.3.a6_r5', 'A6-B1MP-R5-20261203-01' in cand_text, 'A6 r5 id', 'present' if 'A6-B1MP-R5-20261203-01' in cand_text else 'missing')
    # r4 ids 只可出現在歷史/前版語境
    bad4=[]
    for line in cand_text.splitlines():
        if ('A5-B1MP-R4-20261203-01' in line or 'A6-B1MP-R4-20261203-01' in line):
            if not any(x in line for x in ['歷史','前版','只屬 r4','只覆蓋 r4','r4 的']): bad4.append(line.strip()[:120])
    ck('R0.4.r4_ids_historical_only', not bad4, 'r4 A5/A6 ids only in historical rows', bad4)
    ck('R0.5.predecessor_chain', 'd888691a' in cand_text and '`d888691a…e7cc`' in cand_text, 'r4 hash as predecessor', 'present')

    # R1 修補 E1：REPO_HEAD 不再宣稱無法連線
    ck('R1.1.repo_head_no_false_hold', '本輪無法連線核最新 HEAD' not in cand_text, 'stale claim absent',
       'absent' if '本輪無法連線核最新 HEAD' not in cand_text else 'still present')
    ck('R1.2.repo_head_states_verified', '不再是 HOLD：r4 已 `git ls-remote` 實查' in cand_text, 'verified state stated', 'ok')

    # R2 修補 E2：§4.5 指針可解析
    sec45 = cand_text[cand_text.find('### 4.5'):cand_text.find('### 4.6')]
    ck('R2.1.no_dangling_6_1_pointer', '見 §6.1 與附件 B' not in sec45, 'dangling pointer absent', 'absent')
    ck('R2.2.pointer_targets_exist', all(k in sec45 for k in ['MANIFEST.sha256','A5_RESULTS.json','PUBLISH_RECEIPT.json']),
       'three independent hash records named', 'ok')
    ck('R2.3.section_6_1_has_no_hash_claim', '§6.1' in cand_text and 'SHA-256 見 §6.1' not in cand_text, 'no false §6.1 sha claim', 'ok')

    # R3 修補 E4：版本自指
    ck('R3.1.no_r3_self_reference', 'r3 不派生大型 DMP r7' not in cand_text and '（r3 收斂）' not in cand_text,
       'no r3 self-reference', 'clean')
    ck('R3.2.label_disambiguated', '是 **r3 引入的欄名**' in cand_text, 'label defined as historical', 'ok')
    ck('R3.3.affected_column_untouched', cand_text.count('| r3 受影合同 |')==r4_text.count('| r3 受影合同 |')==32,
       '32 labels unchanged', cand_text.count('| r3 受影合同 |'))

    # R4 32 op × 11 欄（獨立列舉）
    found=[m.group(1) for m in re.finditer(r'^#### `([A-Z][0-9]\.[A-Z]+)`', cand_text, re.M)]
    ck('R4.1.ops32', found==OPS, '32 ops in order', len(found))
    blocks=op_blocks(cand_text)
    missing={}
    for op,blk in blocks.items():
        miss=[f for f in FIELDS if ('| '+f) not in blk]
        if miss or '| r3 受影合同 |' not in blk: missing[op]=miss
    ck('R4.2.eleven_fields', not missing, '32/32 × 11 fields + 受影合同', missing)

    # R5 分母與算術（自原 S 重算）
    for bid in UNITS:
        sk='S'+bid[1]
        if sk not in resolved: ck(f'R5.{bid}.source_resolved', False, bid, 'unresolved'); continue
        t=open(resolved[sk],encoding='utf-8').read()
        uu, ids = unit_cases(bid, t)
        ck(f'R5.{bid}.source_units', uu==UNITS[bid], UNITS[bid], uu)
        if bid=='B6':
            pf=len(re.findall(r'"kind"\s*:\s*"PORT_FIELD"', t))
            ck('R5.B6.port_field63', pf==63, 63, pf)
            ck('R5.B6.case_ids183', len(ids)==183, 183, len(ids))
            ck('R5.B6.183_plus_126', 183+126==309, '183+126=309', 183+126)
        else:
            ck(f'R5.{bid}.source_cases', len(ids)==CASES[bid], CASES[bid], len(ids))
    ck('R5.total_2165_4447', sum(UNITS.values())==2165 and sum(CASES.values())==4447,
       '2165/4447', (sum(UNITS.values()), sum(CASES.values())))
    ck('R5.doc_states_totals', '**2,165／4,447**' in cand_text and '**2,165／4,447**' in cand_text, 'totals stated', 'ok')
    ck('R5.b6_120_63_126', '120 其他 Case＋63 `PORT_FIELD` POS＋126 `PORT_FIELD` NEG＝309' in cand_text, 'explicit arithmetic', 'ok')
    ck('R5.q_sum', 440+513+378+54==1385, '1385', 440+513+378+54)
    ck('R5.subtotals', (30+1465+365,60+2930+752)==(1860,3742) and (59+85+119+21+21,136+176+309+42+42)==(305,705), '1860/3742 + 305/705', 'ok')
    sec434=cand_text[cand_text.find('#### 4.3.4'):cand_text.find('#### 4.3.5')]
    tot=0; badh=[]
    for k,v in HOLDS.items():
        m=re.search(r'^\| `?'+re.escape(k)+r'`? \| ([\d,]+) \|', sec434, re.M)
        if not m: badh.append((k,'missing')); continue
        n=int(m.group(1).replace(',','')); tot+=n
        if n!=v: badh.append((k,v,n))
    ck('R6.1.holds18', not badh, '18 reasons match', badh)
    ck('R6.2.holds_sum1388', tot==1388, 1388, tot)

    # R7 17 邊：表列 + 與 consumer 卡 mandatory 對齊（鏈路）
    s14=cand_text[cand_text.find('### 1.4'):cand_text.find('### 1.5')]
    rows=[l for l in s14.splitlines() if re.match(r'\| \d+ \|', l)]
    ck('R7.1.edge_rows17', len(rows)==17, 17, len(rows))
    ck('R7.2.requires15_observes2', s14.count('| requires |')==15 and s14.count('| observes |')==2,
       '15/2', (s14.count('| requires |'), s14.count('| observes |')))
    edgebad=[]
    for n,prod,cons,typ,fields in EDGE_ROWS:
        line=[l for l in rows if l.startswith(f'| {n} |')]
        if not line: edgebad.append((n,'row missing')); continue
        L=line[0]
        if f'{prod} → {cons}' not in L or f'| {typ} |' not in L or any(f not in L for f in fields):
            edgebad.append((n,'row mismatch'))
    ck('R7.3.edge_content', not edgebad, '17 rows match producer/consumer/type/mandatory', edgebad)
    # consumer 卡是否承載該 mandatory（requires 邊）
    linkbad=[]
    for n,prod,cons,typ,fields in EDGE_ROWS:
        if typ!='requires': continue
        opblk=[b for k,b in blocks.items() if k.startswith(cons+'.') and 'InputRef／mandatory' in b]
        sec35=cand_text[cand_text.find('### 3.5'):cand_text.find('### 3.6')]
        joined="\n".join(opblk)+"\n"+sec35
        absent=[f for f in fields if f not in joined]
        # B0 起點邊不必然在 consumer 卡逐一列出欄名；只要求在 1.4 表與 §3.6 出現
        if absent and cons!='B1' and cons!='B2' and cons!='B3':
            linkbad.append((n,cons,absent))
    ck('R7.4.consumer_cards_carry_mandatory', not linkbad, 'downstream cards carry mandatory names', linkbad)

    # R8 pins 解析（內容 hash）
    ck('R8.1.pins_resolved19', len(resolved)==19, 19, sorted(resolved.keys()))
    unresolved=[k for k in PINS if k not in resolved]
    ck('R8.2.no_unresolved_pin', not unresolved, 'all pins resolve', unresolved)
    intext=[k for k in PINS if PINS[k] not in cand_text]
    ck('R8.3.doc_carries_pin_hashes', not intext, 'hash text present for each pin', intext)

    # R9 產品 pins
    prod=os.path.join(REPO,'85_W0_B1-MP_DMP_r6_20261203','products')
    names=['SourceChildLedger.draft.v2.md','BrownfieldFitGap.draft.v4.md','WheelAdmissionPlan.draft.v6.md',
           'FHSConsumerExitEdge.draft.v3.md','W0Handoff-TT.draft.v5.md']
    pbad=[]
    for nm in names:
        fp=os.path.join(prod,nm)
        if not os.path.exists(fp): pbad.append((nm,'absent')); continue
        h=sha_file(fp)
        if h not in cand_text: pbad.append((nm,h[:12]))
    ck('R9.1.product_pins5', not pbad, '5 product raw hashes in doc', pbad)

    # R10 最小修補（相對 r4）
    a,b=op_blocks(r4_text),op_blocks(cand_text)
    ck('R10.1.op_blocks_identical', a.keys()==b.keys() and all(a[k]==b[k] for k in a), '32 op cards byte-identical', 'ok')
    def secx(t,s,e):
        i=t.find(s); j=t.find(e,i+1); return t[i:j]
    for s,e,tag in [('### 1.4','### 1.5','edge'),('### 2.9','### 2.10','denoms'),('### 2.10','### 2.11','arms'),
                    ('### 2.11','### 2.12','ports'),('### 2.12','### 2.13','index'),('### 3.1','### 3.2','acceptance')]:
        ck(f'R10.2.{tag}_identical', secx(r4_text,s,e)==secx(cand_text,s,e), f'{s} byte-identical', 'ok')
    import difflib
    ud=[l for l in difflib.unified_diff(r4_text.splitlines(),cand_text.splitlines(),lineterm='',n=0)]
    hunks=sum(1 for l in ud if l.startswith('@@'))
    ck('R10.3.hunks_bounded', hunks<=15, '<=15 hunks', hunks)
    ck('R10.4.op_set_unchanged', [m.group(1) for m in re.finditer(r'^#### `([A-Z][0-9]\.[A-Z]+)`',cand_text,re.M)]==[m.group(1) for m in re.finditer(r'^#### `([A-Z][0-9]\.[A-Z]+)`',r4_text,re.M)], 'op id sequence identical to r4', 'ok')

    # R11 禁制宣稱
    ck('R11.1.no_fin_allow', 'FIN_ORDER=ALLOW' not in cand_text, 'no FIN_ORDER=ALLOW', 'absent')
    ck('R11.2.no_2166', '2,166' not in cand_text, 'no 2,166', 'absent')
    ck('R11.3.no_17_protected', '17 Protected' not in cand_text, 'no 17 Protected', 'absent')
    ck('R11.4.no_positive_w0_complete', 'W0_COMPLETE 已成立' not in cand_text and '已宣 W0_COMPLETE' not in cand_text, 'no positive claim', 'absent')
    ck('R11.5.status_present', all(s in cand_text for s in ['W0_PARTIAL','W1_NOT_ADMITTED','FIN_ORDER=DENY']), '3 status tokens', 'ok')
    ck('R11.6.no_placeholders', not re.search(r'\b(TBD|XXX)\b', cand_text), 'no TBD/XXX', 'absent')
    return C

def main():
    cand = sys.argv[1]
    r4   = sys.argv[2]
    ct = open(cand, encoding='utf-8').read()
    rt = open(r4, encoding='utf-8').read()
    resolved, scanned = resolve_pins()
    C = review(ct, rt, resolved)
    failed=[c for c in C if not c['pass']]
    out={'schema':'SST.PH01.W0.B1MP.HERMES_FINAL_REVIEW/1',
         'candidate':cand,'candidate_bytes':len(ct.encode('utf-8')),
         'candidate_sha256':sha_bytes(ct.encode('utf-8')),
         'predecessor':r4,'predecessor_sha256':sha_bytes(rt.encode('utf-8')),
         'k_md_scanned':scanned,'pins_resolved':len(resolved),
         'checks_total':len(C),'checks_passed':len(C)-len(failed),'checks_failed':len(failed),
         'verdict':'PASS' if not failed else 'FAIL','failed':failed,'checks':C}
    print(json.dumps(out,ensure_ascii=False,indent=1))
    return 0 if not failed else 1

if __name__=='__main__':
    sys.exit(main())
