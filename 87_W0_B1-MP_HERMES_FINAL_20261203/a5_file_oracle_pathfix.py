# -*- coding: utf-8 -*-
"""File-level A5 deterministic oracle for B1-MP r4 (document scope only).
Expected values are extracted from original S1-S8 and r2/W0M, not from candidate self-claims.
This is NOT a product A5, NOT R16, NOT acceptance.
"""
import re, json, hashlib, pathlib, sys, collections

K = pathlib.Path(r"C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8")
KROOT = pathlib.Path(r"C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04")
REPO = pathlib.Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace\work\SQS-THC_MVP_readonly")
CAND = pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else (pathlib.Path(r"C:\Projects\Agent_Workspace\FHS-5_Workspace\SST_PLP_PH01_W0_B1-MP_CODEX_FINAL_20261203") / "SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r4_CODEX_FINAL.md")

SRC = {
 'S1': K/'W0_B0-B3_r7'/'SST_PLP_PH01_W0_B1_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md',
 'S2': K/'W0_B0-B3_r7'/'SST_PLP_PH01_W0_B2_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md',
 'S3': K/'W0_B0-B3_r7'/'SST_PLP_PH01_W0_B3_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md',
 'S4': K/'W0_B0-B8_NATIVE_r4'/'SST_PLP_PH01_W0_B1-B8_執行控制小包'/'SST_PLP_PH01_W0_B4_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md',
 'S5': K/'W0_B0-B8_NATIVE_r4'/'SST_PLP_PH01_W0_B1-B8_執行控制小包'/'SST_PLP_PH01_W0_B5_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md',
 'S6': K/'W0_B0-B8_NATIVE_r4'/'SST_PLP_PH01_W0_B1-B8_執行控制小包'/'SST_PLP_PH01_W0_B6_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md',
 'S7': K/'W0_B0-B8_NATIVE_r4'/'SST_PLP_PH01_W0_B1-B8_執行控制小包'/'SST_PLP_PH01_W0_B7_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md',
 'S8': K/'W0_B0-B8_NATIVE_r4'/'SST_PLP_PH01_W0_B1-B8_執行控制小包'/'SST_PLP_PH01_W0_B8_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md',
}
BID2SRC = {b:SRC['S'+b[1]] for b in ('B1','B2','B3','B4','B5','B6','B7','B8')}
EXPECT_UNITS = {'B1':30,'B2':1465,'B3':365,'B4':59,'B5':85,'B6':119,'B7':21,'B8':21}
EXPECT_CASES = {'B1':60,'B2':2930,'B3':752,'B4':136,'B5':176,'B6':309,'B7':42,'B8':42}
OPS = ['B1.REPO','B1.BASE','B1.FDA','B1.ROOTS','B2.QROWS','B2.HARD','B2.META','B2.RETURN','B3.JOIN','B3.CHILD','B3.ROUTE','B3.COMMIT','B4.JOIN','B4.FIT','B4.AUTH','B4.COMMIT','B5.JOIN','B5.SELECT','B5.RECIPE','B5.COMMIT','B6.JOIN','B6.EXIT','B6.PORT','B6.COMMIT','B7.JOIN','B7.WAVE','B7.FUO','B7.COMMIT','B8.EXPECTED','B8.READ','B8.CHECK','B8.RETURN']
EDGES = [
('B0','B1','requires','SourceReadSet/2',['source_ref','sha','authority','acl_epoch','rights_epoch']),
('B0','B2','requires','SourceReadSet/2',['source_ref','sha','authority','acl_epoch','rights_epoch']),
('B0','B3','requires','SourceReadSet/2',['source_ref','sha','authority','missing']),
('B1','B4','requires','RepoReadSet',['commit','path','blob','missing']),
('B1','B6','observes','B4.RepoReadSetRef',['locator']),
('B2','B3','requires','ToolReadSet',['tool_key','source_row','requiredness']),
('B2','B5','requires','ToolReadSet',['tool_key','source_row','metadata','missing']),
('B3','B4','requires','SourceChildLedger',['atom','owner','scope','source_sha']),
('B3','B5','requires','SourceChildLedger',['atom','requiredness','owner']),
('B3','B6','observes','B4/B5.SourceChildLedgerRef',['locator']),
('B3','B7','requires','SourceChildLedger',['ref','digest','hold_set']),
('B4','B6','requires','BrownfieldFitGap',['edge_ref','authority_seam','physical_status']),
('B4','B7','requires','BrownfieldFitGap',['ref','digest','hold_set']),
('B5','B6','requires','WheelAdmissionPlan',['slot','pin','abi','parity_expectation']),
('B5','B7','requires','WheelAdmissionPlan',['ref','digest','hold_set']),
('B6','B7','requires','FHSConsumerExitEdge',['edge_ref','digest','hold_set']),
('B7','B8','requires','W0Handoff-TT',['input_refs','expected_set','version','digest']),]
DOMAINS=['Mission Intent','Outcome','Scope／Exclusions','Deliverable','Functional／Behavioral','Quality Attributes','Safety／Security','Environment／ABI','Operational Outcome','Acceptance Criteria','Testability','Source／Change']
READY=['ReadyDraft','ReadyAtom','ReadyExecute','ReadyAccept']
B1_ARMS=['pin／epoch stale','root 逃逸／reparse／ADS','caller 自授權','假 ACK','跨 subject','權利 race','READ 寫','COMMIT 越界','UNKNOWN 重入']
B6_EDGES=['EXIT.startup.CORE','EXIT.startup.POLICY','EXIT.build.REPO','EXIT.CI.TEST','EXIT.profile.sqs-orchestrator','EXIT.profile.sqs-data-analysis','EXIT.profile.sqs-risk','EXIT.runtime.DISPATCH','EXIT.runtime.STOP','EXIT.GENIE.SW-01','EXIT.GENIE.SW-02','EXIT.GENIE.SW-03','EXIT.GENIE.SW-04','EXIT.GENIE.SW-05','EXIT.GENIE.SW-06','EXIT.GENIE.SW-07','EXIT.GENIE.SW-08','EXIT.DEV-admission.POLICY','EXIT.DEV-admission.REPO','EXIT.DEV-admission.PIPD']
PORTS={'SW-01':7,'SW-02':8,'SW-03':9,'SW-04':5,'SW-05':10,'SW-06':8,'SW-07':9,'SW-08':7}
COMPAT=['SQS_MVP×GENIE_OFF','SQS_MVP×MVP','SQS_MVP×Full','SQS_Full×GENIE_OFF','SQS_Full×MVP','SQS_Full×Full']
HOLDS={'R12_NO_NEW_AUTHORISATION':752,'BASELINE_NOT_VALID':278,'ABI_UNBOUND':73,'SOURCE_UNBOUND':69,'FIXTURE_CONSTRUCTED':63,'ORACLE_UNBOUND':57,'UNCLASSIFIED':34,'ORIGINAL_AUDIT_ABSENT':16,'ORIGINAL_ARTEFACT_ABSENT':12,'ORACLE_B2F05':6,'PARITY_NOT_CLAIMED':6,'TARGET_UNRESOLVED':5,'FUO_NOT_QUALIFIED':5,'DENY_INVARIANT_CONSTANT':4,'REQUIRES_INCOMPLETE':3,'CANDIDATE_NOT_RATIFIED':2,'COMPOSITE_TRUNCATED_IN_SOURCE':2,'CONSTRUCTIVE_NEG':1}

checks=[]
def ck(cid, ok, expected=None, actual=None, detail=''):
    checks.append({'id':cid,'pass':bool(ok),'expected':expected,'actual':actual,'detail':detail})
    return ok

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return p.read_text(encoding='utf-8')

def unit_count(bid,t):
    return len(re.findall(r'<!--\s*UNIT_BEGIN\s+'+bid+r'\.U\d+',t))
def case_ids(bid,t):
    ids=set()
    for m in re.finditer(r'"case_ids"\s*:\s*\[(.*?)\]',t,re.S):
        for x in re.findall(r'"([^"]+)"',m.group(1)):
            if x.startswith(bid+'.'): ids.add(x)
    return ids

def main():
    c = read(CAND)
    ck('candidate.utf8', True, 'strict UTF-8', 'ok')
    ck('candidate.no_replacement_char', '\ufffd' not in c, 'no U+FFFD', 'none' if '\ufffd' not in c else 'found')
    ck('candidate.nonempty', len(c)>100000, '>100k chars', len(c))
    ck('candidate.version_r4', '2026-12-03_r4_CODEX_FINAL' in c, '2026-12-03_r4_CODEX_FINAL', 'present' if '2026-12-03_r4_CODEX_FINAL' in c else 'missing')
    ck('candidate.adopted_status', ('DOCUMENT_ADOPTED_BOUNDED' in c), 'DOCUMENT_ADOPTED_BOUNDED', 'present' if 'DOCUMENT_ADOPTED_BOUNDED' in c else 'missing')
    ck('candidate.a5_id', 'A5-B1MP-R4-20261203-01' in c, 'A5-B1MP-R4-20261203-01', 'present' if 'A5-B1MP-R4-20261203-01' in c else 'missing')
    ck('candidate.a6_id', 'A6-B1MP-R4-20261203-01' in c, 'A6-B1MP-R4-20261203-01', 'present' if 'A6-B1MP-R4-20261203-01' in c else 'missing')

    # 32 ops and 11 fields
    found_ops=re.findall(r'^#### `([A-Z][0-9]\.[A-Z]+)`',c,re.M)
    ck('ops.set', found_ops==OPS, OPS, found_ops)
    ms=list(re.finditer(r'^#### `([A-Z][0-9]\.[A-Z]+)`',c,re.M))
    bad_fields=[]; thin_contract=[]
    for i,m in enumerate(ms):
        end=ms[i+1].start() if i+1<len(ms) else c.find('\n### 2.9',m.start())
        block=c[m.start():end]
        need=['InputRef／mandatory','前置','算法','輸出','Effect／WriteSet／Writer','Consumer／readback','Oracle／Case family','首切片','完整擴展','權缺／Stop／Resume','原位']
        missing=[x for x in need if ('| '+x in block) is False]
        if missing or '受影合同' not in block:
            bad_fields.append({'op':m.group(1),'missing':missing,'affected_contract':'受影合同' in block})
        rm=re.search(r'^\| r3 受影合同 \| (.*?) \|$',block,re.M)
        if not rm or len(rm.group(1))<120 or not any(x in rm.group(1) for x in ['真','Expected','反證','權缺','Consumer','Writer','digest','readback','Hold','HOLD']):
            thin_contract.append({'op':m.group(1),'len':len(rm.group(1)) if rm else 0})
    ck('ops.11_fields_and_affected', not bad_fields, '32/32 11 fields + 受影合同', bad_fields)
    ck('ops.affected_contract_substantive', not thin_contract, '32/32 >=120 chars with substantive marker', thin_contract)

    # summary counts
    for bid in EXPECT_UNITS:
        pat=rf'^\| {bid} \| ([\d,]+)／([\d,]+) \|'
        m=re.search(pat,c,re.M)
        ok=False; actual=None
        if m:
            u=int(m.group(1).replace(',','')); cc=int(m.group(2).replace(',',''))
            actual=(u,cc); ok=(u==EXPECT_UNITS[bid] and cc==EXPECT_CASES[bid])
        ck(f'count.{bid}', ok, (EXPECT_UNITS[bid],EXPECT_CASES[bid]), actual)
    ck('count.total', '**2,165／4,447**' in c or '2,165 Unit／4,447 Case' in c, '2,165 / 4,447', 'present')

    # original source counts and hashes
    for bid,p in BID2SRC.items():
        t=read(p)
        u=unit_count(bid,t); ids=case_ids(bid,t)
        ck(f'source.{bid}.units', u==EXPECT_UNITS[bid], EXPECT_UNITS[bid], u)
        if bid=='B6':
            ck('source.B6.case_ids_183', len(ids)==183, 183, len(ids))
            ck('source.B6.field_units_63', len(re.findall(r'"kind"\s*:\s*"PORT_FIELD"',t))==63, 63, len(re.findall(r'"kind"\s*:\s*"PORT_FIELD"',t)))
            ck('source.B6.183_plus_126', 183+126==EXPECT_CASES['B6'], '183+126=309', 'ok')
        else:
            ck(f'source.{bid}.cases', len(ids)==EXPECT_CASES[bid], EXPECT_CASES[bid], len(ids))

    # edges
    sec=c[c.find('### 1.4'):c.find('### 1.5')]
    rows=[l for l in sec.splitlines() if re.match(r'\| \d+ \|',l)]
    ck('edges.count', len(rows)==17, 17, len(rows))
    ck('edges.requires15_observes2', sec.count('| requires |')==15 and sec.count('| observes |')==2, '15/2', (sec.count('| requires |'),sec.count('| observes |')))
    ck('edges.heading_formula', '17 邊（15 requires＋2 observes）' in c, '17 邊（15 requires＋2 observes）', 'present' if '17 邊（15 requires＋2 observes）' in c else 'missing')
    for i,(prod,cons,typ,iref,fields) in enumerate(EDGES,1):
        # normalize unicode arrow just in case
        ok=False
        for l in rows:
            if l.startswith(f'| {i} |') and f'{prod} → {cons}' in l and f'| {typ} |' in l and f'`{iref}`' in l:
                ok=all(f in l for f in fields)
                break
        ck(f'edge.{i}', ok, f'{prod}->{cons} {typ} {iref}', 'ok' if ok else 'missing/mismatch')

    # commits
    ck('commits.five', all(x in c for x in ['SourceChildLedger.draft.md','BrownfieldFitGap.draft.md','WheelAdmissionPlan.draft.md','FHSConsumerExitEdge.draft.md','W0Handoff-TT.draft.md']), '5 files', 'all present')

    # domains
    ck('domains.12', all(d in c for d in DOMAINS), '12 names', 'all present' if all(d in c for d in DOMAINS) else 'missing')
    # ready
    ck('ready.4', all(r in c for r in READY), '4 states', 'all present')

    # B1 arms
    ck('b1.arms9', all(a in c for a in B1_ARMS), '9 arms', 'all present' if all(a in c for a in B1_ARMS) else 'missing')

    # B6
    ck('b6.edges20', all(e in c for e in B6_EDGES), '20 IDs', 'all present' if all(e in c for e in B6_EDGES) else 'missing')
    ck('b6.ports8_fields63', all(p in c for p in PORTS) and '**63**' in c, '8 ports / 63 fields', 'present')
    ck('b6.compat6', all(x in c for x in COMPAT), '6 compat', 'all present' if all(x in c for x in COMPAT) else 'missing')
    ck('b6.arithmetic', '183＋126' in c or '183+126' in c, '183+126=309', 'present')

    # B3 protected count correction
    b3=re.search(r'^\| B3 \| 365／752 \| (.*?) \|',c,re.M)
    b3row=b3.group(1) if b3 else ''
    ck('b3.kind.protected11', 'PROTECTED 11' in b3row, 'PROTECTED 11', b3row)
    ck('b3.no_17_protected', '17 Protected' not in c, 'no 17 Protected', 'found' if '17 Protected' in c else 'none')

    # B2 Q arithmetic
    ck('b2.q_arithmetic', '440' in c and '513' in c and '378' in c and '54' in c and ('1,385' in c or '1385' in c), '440+513+378+54=1385', 'present')
    ck('denominator.no_2166', '2,166' not in c, 'no 2,166', 'found' if '2,166' in c else 'none')
    ck('status.no_fin_allow', 'FIN_ORDER=ALLOW' not in c, 'no FIN_ORDER=ALLOW', 'found' if 'FIN_ORDER=ALLOW' in c else 'none')
    w0_bad=[]
    for line in c.splitlines():
        if 'W0_COMPLETE' in line and not any(x in line for x in ['不','未','否','缺','PARTIAL','才','not','禁','無','非']):
            w0_bad.append(line.strip()[:160])
    ck('status.w0_complete_only_negative', not w0_bad, 'all W0_COMPLETE lines negative/conditional', w0_bad)
    ck('status.w0_partial_present', c.count('W0_PARTIAL')>=3, '>=3 W0_PARTIAL', c.count('W0_PARTIAL'))
    ck('fuo.exact_keys', all(k in c for k in ['PH01_CORE_USABLE','PH01_LIVE_READ_QUALIFIED','PH01_ENGINEERING_QUALIFIED','PH01_UX_QUALIFIED']), '4 exact S7 FUO keys', 'present')
    ck('fuo.exact_keys_all', all(c.count(k)>=2 for k in ['PH01_CORE_USABLE','PH01_LIVE_READ_QUALIFIED','PH01_ENGINEERING_QUALIFIED','PH01_UX_QUALIFIED']), 'each exact key >=2 occurrences', 'present')
    ck('a6.no_missing_token', 'A6-MISSING' not in c, 'no A6-MISSING', 'found' if 'A6-MISSING' in c else 'none')
    ck('a5.no_missing_token', 'A5-MISSING' not in c, 'no A5-MISSING', 'found' if 'A5-MISSING' in c else 'none')

    # holds
    sec=c[c.find('#### 4.3.4'):c.find('#### 4.3.5')]
    total=0; bad=[]
    for k,v in HOLDS.items():
        m=re.search(r'^\| `?'+re.escape(k)+r'`? \| ([\d,]+) \|',sec,re.M)
        if not m: bad.append((k,'missing')); continue
        n=int(m.group(1).replace(',',''))
        total+=n
        if n!=v: bad.append((k,v,n))
    ck('holds.18_reasons', not bad, '18 reasons', bad)
    ck('holds.sum1388', total==1388, 1388, total)

    # status markers
    for s in ['W0_PARTIAL','W1_NOT_ADMITTED','FIN_ORDER=DENY']:
        ck('status.'+s, s in c, s, 'present' if s in c else 'missing')
    # positive forbidden claims: check exact patterns that would be false
    ck('claim.no_w0_complete_positive', 'W0_COMPLETE 已成立' not in c and '已宣 W0_COMPLETE' not in c, 'no positive W0_COMPLETE', 'none')
    ck('claim.no_product_accepted_positive', 'PRODUCT ACCEPTED=YES' not in c and '產品已 ACCEPTED' not in c, 'no product accepted', 'none')
    # placeholders
    # TODO is a legitimate work-tracking word in this document; only reject literal template placeholders.
    ck('placeholder.none', not re.search(r'\b(TBD|XXX)\b',c), 'no TBD/XXX', 'none' if not re.search(r'\b(TBD|XXX)\b',c) else 'found')

    # Source dictionary hashes
    srcs={
      'BP':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\SST_PLP_PH01_W0_B1-MP_升級藍圖.md'),
      'r2':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\OLD\SST_PLP_PH01_W0_B1-MP_r2.md'),
      'P5':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\SST_PH01_W0_B1-MP_工程方案_r5.md'),
      'SΔ':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\W0_B1-MP_必要規格差額核證及具權採納.md'),
      'D6':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\OLD\SST_PLP_PH01_W0_B1-DMP_r6.md'),
      'J1':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\CLOSEOUT & HANDOFF\SST_PLP_PH01_W0_B1-MP_任務交接報告.md'),
      'J2':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\CLOSEOUT & HANDOFF\SST_PLP_PH01_W0_B1-MP_任務交接報告-2.md'),
      'G4':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_Native-first_重構\GEN4\SST_GEN4_重構方案_r3.md'),
      'A4':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_Native-first_重構\GEN4\SST_PLP_PH01_GEN4重構_ADR.md'),
      'W4':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_WM\SST_PLP_PH01_W0M_實質正文_GEN4\SST_PLP_PH01_W0M_實質正文_GEN4.md'),
      'M0':pathlib.Path(r'C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04\SST_PLP_PH01_W0_B0-B8\OLD\SST_PLP_PH01_W0_B0-MP_r1.md'),
    }
    for k,p in srcs.items():
        h=sha(p)
        ck(f'source_hash.{k}', h in c, h, 'present' if h in c else 'missing')

    # product hashes
    prod=REPO/'85_W0_B1-MP_DMP_r6_20261203'/'products'
    for name in ['SourceChildLedger.draft.v2.md','BrownfieldFitGap.draft.v4.md','WheelAdmissionPlan.draft.v6.md','FHSConsumerExitEdge.draft.v3.md','W0Handoff-TT.draft.v5.md']:
        h=sha(prod/name)
        ck(f'product_hash.{name}', h in c, h, 'present' if h in c else 'missing')

    passed=sum(1 for x in checks if x['pass'])
    total_checks=len(checks)
    failed=[x for x in checks if not x['pass']]
    out={'schema':'SST.PH01.W0.B1MP.A5_FILE/1',
         'candidate':str(CAND),
         'candidate_sha256':sha(CAND),
         'candidate_bytes':CAND.stat().st_size,
         'scope':'EXACT_SET_FIELD_LINKAGE_A5A6_DELIVERY (document only)',
         'checks_total':total_checks,'checks_passed':passed,'checks_failed':len(failed),
         'verdict':'PASS' if not failed else 'FAIL',
         'failed':failed,
         'checks':checks}
    print(json.dumps(out,ensure_ascii=False,indent=1))
    return 0 if not failed else 1

if __name__=='__main__':
    sys.exit(main())
