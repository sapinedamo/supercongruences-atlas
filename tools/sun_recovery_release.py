"""Six submitted recovery manuscripts; preserve all dated historical ledgers."""
import csv
import hashlib
import zipfile
from collections import Counter
from pathlib import Path
import sun78_release as previous
import sun_six_release as six

ROOT=Path(__file__).resolve().parents[1]
DOI='https://doi.org/10.5281/zenodo.25738796'
DOC='docs/SUN_RECOVERED_DEC28.md'
papers=six.read('sun_recovered_preprints')
links=six.read('sun_recovered_conjecture_links')
paper_map={p['paper']:p for p in papers}
by_id={r['id']:r for r in links}
labels={'complete-candidate':'Full-scope proof candidate',
        'prior-coverage':'Prior coverage / alternate derivation',
        'partial':'Partial result',
        'related':'Version comparison pending',
        'refuted-clause':'Correction / refuted clause'}
def effective():
    rows=[]
    for old in previous.effective():
        row=dict(old, pre_recovery_status=old['status'],pre_recovery_basis=old['basis'])
        link=by_id.get(row['id'],{})
        for field in ['paper','identifier','deposit_status','code_doi','coverage','locator','scope','priority_note']:
            row['recovery_'+field]=link.get(field,'')
        if link:
            coverage=link['coverage']
            target={'complete-candidate':'complete-candidate','prior-coverage':'earlier-full-claim'}.get(coverage)
            if target:
                row['status']=target
                row['basis']='Recovered series '+link['paper']+' · '+link['deposit_status']+'. '+labels[coverage]+'. '+link['priority_note']+' Independent review remains pending.'
        rows.append(row)
    return rows
def validate():
    assert len(papers)==len(paper_map)==len({p['identifier'] for p in papers})==6
    assert sum(int(p['prepared_pages']) for p in papers)==80
    assert all(p['code_doi']==DOI and not p['public_date'] and p['deposit_status']=='Submitted; awaiting moderator review' for p in papers)
    for p in papers:
        pdf=ROOT/p['pdf']; source=ROOT/p['source_zip']
        assert pdf.read_bytes().startswith(b'%PDF-')
        assert hashlib.sha256(pdf.read_bytes()).hexdigest()==p['pdf_sha256']
        assert hashlib.sha256(source.read_bytes()).hexdigest()==p['source_zip_sha256']
        with zipfile.ZipFile(source) as z:
            assert z.namelist()==['main.tex'] and DOI.encode() in z.read('main.tex')
    old=previous.effective()
    updated=effective()
    assert len(old)==len(updated)==len({r['id'] for r in updated})==453
    assert len(links)==len(by_id)==37 and set(by_id)<={r['id'] for r in old}
    assert Counter(r['coverage'] for r in links)=={'complete-candidate':29,'prior-coverage':3,'refuted-clause':3,'partial':1,'related':1}
    assert all(r['code_doi']==DOI and r['identifier']==paper_map[r['paper']]['identifier'] and r['priority_note'] for r in links)
    change={r['id'] for b,r in zip(old,updated) if r['status']!=b['status']}
    assert change=={r['id'] for r in links if r['coverage'] in ('complete-candidate','prior-coverage')}
    assert all(b['status'] in ('partial','scope-only') for b in old if b['id'] in change)
    assert sum(r['status']=='complete-candidate' for r in updated)==120
    assert sum(r['status']=='earlier-full-claim' for r in updated)==151
    assert sum(r['status']=='complete-candidate' for r in updated if r['id'].startswith('SUN19-'))==37
    assert not change & {r['id'] for r in previous.project()}
    return updated
def paper_table(table,prefix=''):
    return table(['Paper','Title','Hexagon identifier (pending public record)','Prepared pages','Files'],
                 [[p['paper'],p['title'],'['+p['identifier']+']('+p['hexagon_url']+')',p['prepared_pages'],
                   '[PDF]('+prefix+p['pdf']+') · [Source ZIP]('+prefix+p['source_zip']+')'] for p in papers])
def opening(table):
    new=validate()
    return [
        '## Recovered Sun manuscripts and current catalogue balance',
        '**28 December 2026 (Bogotá; 29 December UTC).** All six manuscripts were submitted to HexagonMath and compiled successfully. They await moderator review. The assigned version URLs may not resolve until publication; the PDFs and exact submitted source archives are available here. Neither a submission nor a public GitHub copy constitutes peer review.',
        paper_table(table),
        '[Published Zenodo reproducibility supplement · 10.5281/zenodo.25738796]('+DOI+') · [Manuscript metadata and checksums](catalog/sun_recovered_preprints.csv) · [37-entry crosswalk, with scope and credit](catalog/sun_recovered_conjecture_links.csv) · [Detailed scope and outstanding recovery]('+DOC+')',
        'The six manuscripts cover 30 principal source records: the 18 recovered items, two extra entries (AIMS 5.2 and early 2.19), five Debrecen entries, three N20 applications, and Sun 2019 entries 63 and 64. Debrecen 4.11 already follows from Mao and Sun–Ye. Two further earlier results (2020-C 2.1 and 2021 2.4) are credited separately. Thus 29 records move to full-scope proof candidates, and three to earlier complete/combined coverage. This is a count of source IDs, not distinct mathematical conjectures or new discoveries. Three printed discrepancies and Sun 28(i) are separately recorded; the early 2.33 comparison is not promoted.',
        '**Current evidence ledger (453 records; includes submitted proof candidates).** The earlier 28 December table below is preserved as the pre-recovery snapshot.',
        six.counts_table(table,new),
        '[Current recovery-aware ledger](catalog/effective_status_recovered_dec28.csv) · [Pre-recovery snapshot](catalog/effective_status_dec28.csv). The original 18-entry project is unchanged: 15 complete proof candidates in 13 public preprints, three partial entries. The Sun 2019 subset now has 35 candidates in earlier public Hexagon preprints and two in the new submitted series (63 and 64).',
        'Further recovery: N13 contains arguments to audit for AIMS 5.25–5.27, 5.32, 5.40, 5.42–5.46 (5.42 needs an explicit modulus interpretation); the literal 5.41 has a counterexample, with a proposed corrected range. These are not counted as verified complete or newly submitted. See the [recovery queue and overlap discussion]('+DOC+'#further-recovery).'
    ]
def outputs(table):
    return {'catalog/effective_status_recovered_dec28.csv':six.csv_text(validate())}
if __name__=='__main__':
    r=validate()
    print('Validated six submissions, 37 crosswalk records and 453 effective records:',Counter(x['status'] for x in r))
