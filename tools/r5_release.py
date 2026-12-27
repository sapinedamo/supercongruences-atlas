"""R5 deposit crosswalk and conservative evidence summary."""
import csv
from collections import Counter, defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):
 with (ROOT/'catalog'/(name+'.csv')).open(encoding='utf8',newline='') as f:
  return list(csv.DictReader(f))
papers=read('r5_preprints')
public_dates={p['identifier']:p['public_date'] for p in papers if p['deposit_status']=='Published'}
rows=read('r5_conjecture_links')
ledger=read('effective_status_r5')
by_id=defaultdict(list)
for row in rows: by_id[row['id']].append(row)
coverage_labels={'complete-candidate':'Complete proof candidate','partial':'Partial result','refuted-clause':'Correction / refuted clause','prior-coverage':'Prior coverage / alternate derivation','domain-issue':'Domain issue'}
statuslabels={'earlier-full-claim':'Earlier complete claim or combined coverage','complete-candidate':'Complete proof candidate','partial':'Partial result','unresolved':'Unresolved; no matching proof or partial result located','scope-only':'Related work / scope only; no established coverage','refuted-or-discrepancy':'Refuted clause or printed discrepancy','domain-or-version':'Domain or version issue'}
def validate():
 assert len(papers)==14 and len({x['identifier'] for x in papers})==14
 assert sum(int(x['prepared_pages']) for x in papers)==166
 assert all((x['deposit_status']=='Published') == bool(x['public_date']) for x in papers)
 p={x['paper']:x for x in papers}
 assert len(rows)==len({(x['id'],x['paper']) for x in rows})==65
 assert all(r['identifier']==p[r['paper']]['identifier'] and r['url']==p[r['paper']]['url'] and r['deposit_status']==p[r['paper']]['deposit_status'] and r['coverage'] in coverage_labels and r['priority_note'] for r in rows)
 allids={x['id'] for x in read('combined_progress')+read('supplementary_sources')}
 assert len(ledger)==len({x['id'] for x in ledger})==453 and {x['id'] for x in ledger}==allids
 assert set(by_id)<=allids and all(x['status'] in statuslabels for x in ledger)
 assert all(x['r5_links']=='; '.join(y['url'] for y in by_id[x['id']]) for x in ledger)
 for i in ('SUN19-024','SUN19-080','SUN19-081','AT-255'):
  assert next(x for x in ledger if x['id']==i)['status']=='complete-candidate'
 a=[x for x in read('review_81') if x['cohort']!='additional']
 assert Counter(x['status'] for x in a)=={'proposed-proof':37,'partial':18,'unresolved':13,'refuted':11,'prior-full':1,'scope':1}
 return a
def opening(table,link):
 a=validate()
 groups=[[x for x in ledger if x['catalogue']=='main'],[x for x in ledger if x['catalogue']=='supplementary'],ledger,[x for x in ledger if x['id'].startswith('SUN19-')]]
 counts=[Counter(x['status'] for x in g) for g in groups]
 public=[p for p in papers if p['deposit_status']=='Published']
 pending=[p for p in papers if p['deposit_status']!='Published']
 public_pages=sum(int(p['prepared_pages']) for p in public)
 status_checked=papers[0]['status_checked']
 return ['## R5 supercongruence series',
  f'**14 deposited manuscripts, 166 prepared PDF pages.** HexagonMath snapshot checked {status_checked}: **{len(public)} public preprints** ({public_pages} prepared pages) and **{len(pending)} under review** with reserved identifiers. The pending links may become accessible only upon publication. The new deposits repeat, extend or complete earlier arguments; they are not fourteen new conjectures. The full-scope proposals await independent verification.',
  table(['Paper','HexagonMath','Deposit state','Pages','Scope'],[[x['paper']+' · '+x['title'],link(x['identifier'],x['url']),x['deposit_status'],x['prepared_pages'],x['scope']] for x in papers]),
  '[Code and reproducibility: Zenodo 10.5281/zenodo.25674100](https://doi.org/10.5281/zenodo.25674100) · [65 statement links and credit](docs/R5_SUPERCONGRUENCES.md) · [CSV](catalog/r5_conjecture_links.csv). Prior public dates and author attributions remain in the existing history; reserved identifiers establish no public priority.',
  '## Current catalogue status (R5)',
  '**Historical snapshot at R5.** For the later eight transitions see the [27 December balance](#current-catalogue-status-27-december-2026).',
  table(['Current evidence status','Main (411)','Supplement (42)','All (453)','Sun 2019 (100)'],[[v,*[c[k] for c in counts]] for k,v in statuslabels.items()]+[['**Total**',*[len(g) for g in groups]]]),
  'Source records are counted once by ID, not as unique mathematical conjectures; some are overlapping editions or individual clauses. Scope-only records have no confirmed exact proof or partial result and are separated from explicitly unresolved entries. Refuted clauses can leave surviving problems. An unresolved or scope-only classification is not proof that the conjecture remains open in the literature. [Machine-readable evidence ledger](catalog/effective_status_r5.csv).',
  '## Follow-up on partial entries',
  '**R5 snapshot:** the next six manuscripts supersede eight of these partial decisions; refer to the current ledger above.',
  '**11 of the 29 previously partial entries in the 81-entry selection now have complete proof candidates; 18 remain partial.** The updated 81-entry register has **37 complete candidates, 18 partial, 13 unresolved, 11 entries with a refuted clause, one earlier solution and one domain issue**. AIMS 5.34 (AT-255) is an additional complete candidate, outside the 81. The four new promotions relative to the previous snapshot are Sun 24, 80, 81 and AIMS 5.34. Prior contributions and historical groups are not counted again.',
  '[Every follow-up decision and remaining step](docs/PARTIAL_REVIEW.md) · [CSV](catalog/partial_review_30.csv) · [Reproduction and GPU checks](tools/partial_review/README.md)']
if __name__=='__main__':
 validate()
 print('R5 catalogue and crosswalk verified:',Counter(x['status'] for x in ledger))
