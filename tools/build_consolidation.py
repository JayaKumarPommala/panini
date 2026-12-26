import csv, json, zipfile, pathlib, collections, unicodedata, hashlib, shutil
root=pathlib.Path('panini-audit')
out=root/'consolidated';out.mkdir(exist_ok=True)
p=next(root.rglob('*D1061*.zip')); z=zipfile.ZipFile(p)
eng=root/'engine/sanskrit-engine'
def rows_from_zip(z,name):
    n=next(n for n in z.namelist() if n.split('/')[-1]==name)
    return list(csv.DictReader(z.read(n).decode('utf-8-sig').splitlines()))
def write_csv(filename,rows,fieldnames=None):
    with (out/filename).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fieldnames or list(rows[0]));w.writeheader();w.writerows(rows)
research=rows_from_zip(z,'SUTRA_MASTER.csv')
detail=json.loads(z.read('DETAILED_RECORDS.json'))
d={r['id']:r for r in detail}
cov={r['rule_id']:r for r in csv.DictReader((eng/'docs/RULE_COVERAGE.tsv').open(),delimiter='\t')}
texts={r['index']:r['sutra'] for r in csv.DictReader((eng/'sanskrit_engine/data/sutranI.tsv').open(),delimiter='\t')}
assert len(research)==len({r['id'] for r in research})==len(cov)==len(texts)==3983
assert {r['id'] for r in research}==cov.keys()==texts.keys()
assert len(d)==len(detail)==1061 and d.keys()<=cov.keys()
notes=collections.defaultdict(list)
for path in sorted((eng/'sanskrit_engine/data').glob('*.tsv')):
    for a in csv.DictReader(path.open(),delimiter='\t'):
        rid=a.get('rule_id')
        if not rid:continue
        alignment=a.get('alignment') or a.get('source_alignment') or ''
        note=a.get('collation') or a.get('collation_note') or a.get('reason') or ''
        if note and (alignment and 'exact' not in alignment.lower() or path.name=='source_collation.tsv'):
            notes[rid].append({'file':path.name,'alignment':alignment,'note':note})
norm=lambda s: ''.join(unicodedata.normalize('NFC',s).split())
combined=[]
for r in research:
    i=r['id']; c=cov[i]; e=texts[i]
    match='exact' if r['original']==e else 'NFC_whitespace_only' if norm(r['original'])==norm(e) else 'different_after_NFC_whitespace'
    combined.append({**r,'engine_catalogue_text':e,'text_comparison':match,
        'engine_mapping':c['combined_status'],'native_status':c['status'],'native_handler':c['handler'],
        'reference_status':c['reference_status'],'reference_backend':c['reference_backend'],
        'reference_witness':c['reference_witness'],'reference_event':c['reference_event'],
        'reference_source_alignment':c['reference_source_alignment'],
        'engine_collation_notes_json':json.dumps(notes[i],ensure_ascii=False),
        'deeper_record_present':'yes' if i in d else 'no',
        'complete_scholarly_audit':'not recorded complete',
        'native_action':'implement from saved E3 and reference witness' if c['combined_status']=='reference' else 'retain bounded handler; integrate and broaden only on concrete gap',
        'source_action':'compare existing witness readings; no automatic overwrite' if match=='different_after_NFC_whitespace' else 'retain original witnesses',
        'checkpoint':'E3-3983-D1061','engine_commit':'d16ab03cd43efc7395c4d4afb0d0dceadaba53ce'})
write_csv('CONSOLIDATED_SUTRA_ENGINE_LEDGER.csv',combined)
pending=[r for r in combined if r['engine_mapping']=='reference']
pending.sort(key=lambda r:(r['deeper_record_present']!='yes',r['text_comparison']=='different_after_NFC_whitespace',tuple(map(int,r['id'].split('.')))))
write_csv('NATIVE_PENDING_2039.csv',pending)
variants=[r for r in combined if r['text_comparison']=='different_after_NFC_whitespace']
write_csv('TEXT_ALIGNMENT_QUEUE_480.csv',variants)
write_csv('NATIVE_BOUNDED_1944.csv',[r for r in combined if r['engine_mapping']!='reference'])
summary=[]
for ch in range(1,9):
    rr=[r for r in combined if int(r['id'].split('.')[0])==ch]
    summary.append({'chapter':ch,'total':len(rr),'E3':sum(r['extraction_level']=='E3' for r in rr),'native_bounded':sum(r['engine_mapping']!='reference' for r in rr),'reference_only':sum(r['engine_mapping']=='reference' for r in rr),'native_and_reference':sum(r['engine_mapping']=='both' for r in rr),'deeper_records':sum(r['deeper_record_present']=='yes' for r in rr),'reference_only_with_deeper':sum(r['deeper_record_present']=='yes' and r['engine_mapping']=='reference' for r in rr),'reference_only_without_deeper':sum(r['deeper_record_present']=='no' and r['engine_mapping']=='reference' for r in rr),'text_differences':sum(r['text_comparison']=='different_after_NFC_whitespace' for r in rr)})
write_csv('CHAPTER_RECONCILIATION.csv',summary)
previous=[]
for oldpath in sorted(root.glob('Research/**/*zip')):
    pass
for oldpath in sorted(root.rglob('panini-E3-*.zip')):
    if oldpath==p:continue
    with zipfile.ZipFile(oldpath) as oz:
        old=json.loads(oz.read(next(n for n in oz.namelist() if n.endswith('DETAILED_RECORDS.json'))))
        previous.append({'archive':oldpath.name,'detailed_records':len(old),'missing_in_latest':sum(r['id'] not in d for r in old),'identical_in_latest':sum(d.get(r['id'])==r for r in old),'archive_crc_ok':oz.testzip() is None})
assert all(x['missing_in_latest']==0 and x['detailed_records']==x['identical_in_latest'] for x in previous)
for name in ['DETAILED_RECORDS.json','SOURCE_REGISTRY.csv','COVERAGE_LEDGER.csv','REMAINING_AUDIT_LEDGER.csv','DEPENDENCY_CANDIDATES_CUMULATIVE.csv','DEPENDENCY_GRAPH.dot','MATHEMATICAL_NOTES.md','PANINI_COMPUTATIONAL_ARCHITECTURE.md']:
    (out/name).write_bytes(z.read(name))
for name in ['RULE_COVERAGE.tsv','REMAINING_RULES.tsv','IMPLEMENTATION_LEDGER.md']:
    shutil.copyfile(eng/'docs'/name,out/('ENGINE_'+name))
shutil.copyfile(eng/'sanskrit_engine/data/sutranI.tsv',out/'ENGINE_PINNED_SUTRAS.tsv')
shutil.copyfile(root/'native-tests-verbose.log',out/'ENGINE_TESTS.log')
stats={'matched_ids':len(combined),'E3_records':sum(r['extraction_level']=='E3' for r in combined),'deep':len(d),'mapping':dict(collections.Counter(r['engine_mapping'] for r in combined)),'deep_by_mapping':dict(collections.Counter(r['engine_mapping'] for r in combined if r['deeper_record_present']=='yes')),'text_alignment':dict(collections.Counter(r['text_comparison'] for r in combined)),'text_diff_with_existing_collation_notes':sum(bool(notes[r['id']]) for r in variants),'text_diff_by_mapping':dict(collections.Counter(r['engine_mapping'] for r in variants)),'earlier_archive_checks':previous,'archived_checkpoint_index_count':len(json.loads((out/'CHECKPOINT_INDEX.json').read_text())),'native_tests':{'discovered':205,'passed':194,'skipped':11,'failures':0},'research_archive_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'engine_commit':'d16ab03cd43efc7395c4d4afb0d0dceadaba53ce'}
(out/'RECONCILIATION_SUMMARY.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(stats,indent=2))
print('CHAPTERS',summary)
assert len(pending)==2039 and len(variants)==480
