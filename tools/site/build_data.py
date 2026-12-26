import csv,json,pathlib,collections
root=pathlib.Path(__file__).resolve().parents[2]; out=root/'docs/data'; out.mkdir(parents=True,exist_ok=True)
def read(p):return list(csv.DictReader((root/p).open(encoding='utf-8-sig')))
def save(p,d):(out/p).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),encoding='utf8')
rows=read('corpus/CONSOLIDATED_SUTRA_ENGINE_LEDGER.csv')
deep={x['id']:x for x in json.loads((root/'corpus/DETAILED_RECORDS.json').read_text())}
assert len(rows)==len({r['id'] for r in rows})==3983 and len(deep)==1061
# Preserve original field values; use lists of rule IDs for the search index, compact enough for a first load.
idx=[]; grouped=collections.defaultdict(list)
for r in rows:
 id=r['id']; p='.'.join(id.split('.')[:2]); grouped[p].append(r)
 idx.append([id,r['original'],r['classification'],r['engine_mapping'],r['deeper_record_present']=='yes',r['text_comparison']=='different_after_NFC_whitespace',r['operation']])
for p, rr in grouped.items():
 save(f'pada-{p}.json',[{**r,'deep':deep.get(r['id'])} for r in rr])
save('index.json',idx)
save('summary.json',{'chapters':read('audits/CHAPTER_RECONCILIATION.csv'),'padas':read('audits/COVERAGE_LEDGER.csv'),'totals':{'total':len(rows),'native':sum(r['engine_mapping']!='reference' for r in rows),'referenceOnly':sum(r['engine_mapping']=='reference' for r in rows),'deep':len(deep),'textFlags':sum(r['text_comparison']=='different_after_NFC_whitespace' for r in rows)},'sources':read('sources/SOURCE_REGISTRY.csv'),'checkpoint':'E3-3983-D1061','engine':'v0.30.0','audit':json.loads((root/'audits/RECONCILIATION_SUMMARY.json').read_text())})
print('padas',len(grouped),'records',len(rows),'bytes',sum(p.stat().st_size for p in out.iterdir()))
