"""Dated six-manuscript overlay; preserve the R5 and baseline ledgers."""
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOI = 'https://doi.org/10.5281/zenodo.25699830'
DOC = 'docs/SUN_SIX_DEC27.md'
DATE = '2026-12-27'
IDS = {'SUN19-006','SUN19-017','SUN19-026','SUN19-031',
       'SUN19-048','SUN19-061','DUAL-04','DUAL-06'}
MIRROR = ROOT / 'tools/sun_six_dec27/release'


def read(stem):
    with (ROOT / 'catalog' / (stem + '.csv')).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))


papers = read('sun_six_preprints')
links = read('sun_six_conjecture_links')
by_id = {row['id']: row for row in links}
r5 = read('effective_status_r5')
old_review = read('review_81')
old_partial = read('partial_review_30')


def effective():
    rows = []
    for old in r5:
        row = dict(old)
        row['r5_status'] = old['status']
        row['r5_basis'] = old['basis']
        link = by_id.get(old['id'])
        row['six_paper'] = link['paper'] if link else ''
        row['six_identifier'] = link['identifier'] if link else ''
        row['six_deposit_status'] = link['deposit_status'] if link else ''
        row['six_code_doi'] = DOI if link else ''
        if link:
            row['status'] = 'complete-candidate'
            row['basis'] = '27 December 2026 submitted six-manuscript series; complete proof candidate, independent review pending'
        rows.append(row)
    return rows


def review_rows():
    rows = []
    for old in old_review:
        row = dict(old)
        row.update(r5_status=old['status'], r5_summary=old['summary'],
                   r5_argument=old['argument'])
        link = by_id.get(row['id'])
        row['six_identifier'] = link['identifier'] if link else ''
        if link:
            row.update(status='proposed-proof', summary=link['scope'], argument=DOC)
        rows.append(row)
    return rows


def follow_rows():
    rows = []
    for old in old_partial:
        row = dict(old)
        row.update(r5_status=old['status'], r5_scope=old['scope'],
                   r5_argument=old['argument'], r5_dependencies=old['dependencies'])
        link = by_id.get(row['id'])
        row['six_identifier'] = link['identifier'] if link else ''
        if link:
            row.update(status='proposed-proof', paper='Six-manuscript '+link['paper']+', '+link['locator'],
                       scope=link['scope'], dependencies=link['priority_note'], argument=DOC)
        rows.append(row)
    return rows


def csv_text(rows):
    output = io.StringIO(newline='')
    w = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return output.getvalue()


def verify_mirror():
    manifest = (MIRROR / 'SHA256SUMS').read_text(encoding='utf8').splitlines()
    names = set()
    for line in manifest:
        expected, name = line.split('  ', 1)
        path = MIRROR / name
        assert not Path(name).is_absolute() and '..' not in Path(name).parts and name not in names
        assert path.is_file() and not path.is_symlink()
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, name
        names.add(name)
    assert len(names) == 72 and {str(x.relative_to(MIRROR)) for x in MIRROR.rglob('*') if x.is_file()} == names | {'SHA256SUMS'}
    entries = json.loads((MIRROR / 'checks.json').read_text(encoding='utf8'))
    assert len(entries) == 31
    assert Counter(x['paper'] for x in entries) == {1:1,2:2,3:2,4:4,5:7,6:15}


def validate():
    assert len(papers) == 6 and len({p['identifier'] for p in papers}) == 6
    assert sum(int(p['prepared_pages']) for p in papers) == 115
    assert all(p['deposit_status'] == 'Submitted; receipt confirmed' and not p['public_date'] and p['code_doi'] == DOI for p in papers)
    assert len(links) == len(by_id) == 8 and set(by_id) == IDS
    pmap = {p['paper']:p for p in papers}
    assert all(r['identifier'] == pmap[r['paper']]['identifier'] and r['deposit_status'] == pmap[r['paper']]['deposit_status'] and r['coverage'] == 'complete-candidate' and r['priority_note'] and r['locator'] and r['code_doi'] == DOI for r in links)
    assert all(r['status'] == 'partial' for r in r5 if r['id'] in IDS)
    assert all(r['status'] == 'partial' for r in old_review if r['id'] in IDS)
    assert all(r['status'] == 'partial' for r in old_partial if r['id'] in IDS)
    new = effective()
    assert len(r5) == len(new) == len({x['id'] for x in new}) == 453
    assert {old['id'] for old,row in zip(r5,new) if old['status'] != row['status']} == IDS
    counts = Counter(x['status'] for x in new)
    assert counts['complete-candidate'] == 84 and counts['partial'] == 102
    batch = [r for r in review_rows() if r['cohort'] != 'additional']
    assert len(batch) == 81 and Counter(r['status'] for r in batch) == {'proposed-proof':45,'partial':10,'unresolved':13,'refuted':11,'prior-full':1,'scope':1}
    assert Counter(r['status'] for r in follow_rows()) == {'proposed-proof':20,'partial':10}
    verify_mirror()


def counts_table(table):
    import r5_release as historical
    rows = effective()
    groups = [[x for x in rows if x['catalogue']=='main'],
              [x for x in rows if x['catalogue']=='supplementary'],
              rows,[x for x in rows if x['id'].startswith('SUN19-')]]
    counts = [Counter(x['status'] for x in g) for g in groups]
    return table(['Current evidence status','Main (411)','Supplement (42)','All (453)','Sun 2019 (100)'],
                 [[v,*[c[k] for c in counts]] for k,v in historical.statuslabels.items()] + [['**Total**',*[len(g) for g in groups]]])


def paper_table(table):
    return table(['Paper','Assigned HexagonMath ID','Deposit state','Pages','Scope'],
                 [[x['paper']+' · '+x['title'],'`'+x['identifier']+'`',x['deposit_status'],x['prepared_pages'],x['scope']] for x in papers])


def opening(table, link):
    validate()
    return ['## Six Sun manuscripts (27 December 2026)',
        '**Six further deposits, 115 prepared pages; eight existing source records now have complete proof candidates.** All six compiled in HexagonMath and received assigned identifiers on 27 December 2026. Publication/moderation is separate; the receipts do not establish public priority or correctness. Authors: Santiago Pineda Montoya and Vedran Menđušić.',
        paper_table(table),
        '[Published computational supplement, Zenodo 10.5281/zenodo.25699830](https://doi.org/10.5281/zenodo.25699830) · [Eight-entry concordance and previous credit](docs/SUN_SIX_DEC27.md) · [31 programs, exact certificates and logs](tools/sun_six_dec27/) · [Deposits CSV](catalog/sun_six_preprints.csv) · [Statement crosswalk CSV](catalog/sun_six_conjecture_links.csv).',
        '## Current catalogue status (27 December 2026)',
        counts_table(table),
        '**Eight transitions, not eight additional catalogue records:** six main Sun 2019 IDs and two supplementary dual-sequence IDs moved from partial to complete proof candidate. No historical public-credit record was reassigned. The 81-entry selection now contains **45 complete candidates, 10 partial, 13 unresolved, 11 refuted-clause entries, one earlier solution and one domain issue**. Of the 29 previously partial entries, 19 now have full-scope candidates and 10 remain partial. The R5 register below is the historical snapshot.',
        '[Current evidence ledger (453 IDs)](catalog/effective_status_dec27.csv) · [Current 81-entry review](catalog/review_81_dec27.csv) · [Current 30-entry follow-up](catalog/partial_review_dec27.csv). Complete candidate denotes asserted full scope, not independently established mathematical closure; the eight source entries include earlier results and alternative arguments.']


def review_notice():
    return ('> **27 December 2026 update:** the [six-manuscript series](SUN_SIX_DEC27.md) '
            'supersedes eight of the partial decisions below. The current 81-entry balance '
            'is 45 proposed proofs and 10 partial results, with other categories unchanged. '
            'See [the current machine-readable review](../catalog/review_81_dec27.csv). '
            'The original R5 table is retained as a dated comparison.\n\n')


def document(table):
    lines = ['# Six Sun manuscripts — 27 December 2026',
        'Santiago Pineda Montoya and Vedran Menđušić. All six submission receipts and successful compile previews were confirmed on 27 December 2026. No public publication date is asserted for these manuscripts. The code archive is already public. All eight full-scope arguments are proposals awaiting independent mathematical verification.',
        '[Atlas](../README.md) · [Manuscript index](../papers/README.md) · [Statement crosswalk](../catalog/sun_six_conjecture_links.csv) · [Effective ledger](../catalog/effective_status_dec27.csv)',
        '## Submitted manuscripts', paper_table(table),
        'The assigned HexagonMath identifiers are not public version links. All six manuscripts cite [Zenodo 10.5281/zenodo.25699830](https://doi.org/10.5281/zenodo.25699830), CC BY 4.0, version 1.0.0, published 27 December 2026.',
        '## Exact source-entry concordance',
        table(['Catalogue ID','Paper and locator','Scope of submitted proof candidate','Earlier credit and inputs'],
              [[x['id'],x['paper']+' · '+x['locator'],x['scope'],x['priority_note']] for x in links]),
        'All eight IDs were partial at R5. The two dual-sequence IDs refer to Z.-W. Sun, [arXiv:1512.00712v5](https://arxiv.org/abs/1512.00712v5), not similarly numbered conjectures of Z.-H. Sun. The six 2019 entries belong to [Open conjectures on congruences](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01). Earlier results remain credited; no date of submission establishes public priority.',
        '## Current balance', counts_table(table),
        'In the separate 81-entry register: 45 complete candidates, 10 partial results, 13 unresolved, 11 entries with refuted clauses, one earlier solution and one domain issue. The 30-entry follow-up includes 20 complete candidates (19 within the 81 and AIMS 5.34 outside it) and 10 partial results. The original 411 + 42 source records do not change. Counts concern source entries rather than unique formulas or new theorems.',
        '## Reproducibility',
        'The [published archive](https://doi.org/10.5281/zenodo.25699830) is mirrored exactly under [tools/sun_six_dec27/release](../tools/sun_six_dec27/release/). It contains 31 programs, saved records, checksums and a runner. The reference CPU run reproduced 31/31 records. The separate certificates for the Catalan correction in Paper VI have 990/988 relations, 233/237 nonzero multipliers, and 253 coordinates each; this does not double the conjecture count. Finite certificates and test runs cannot establish validity of the symbolic reductions and all-prime/all-height proof arguments.',
        '```sh\ncd tools/sun_six_dec27/release\npython3 -m pip install -r requirements.txt\npython3 run_all.py --integrity-only\npython3 run_all.py --jobs 3\n```',
        'The manuscript text is a mix of human-written and AI-generated material; some parts, but not all, have been checked and understood by a human. ChatGPT and OpenAI Codex assisted with mathematical exploration, drafting and computation. The deposit receipts are not peer review or formal proof verification.']
    return '\n\n'.join(lines)+'\n'


def outputs(table):
    validate()
    return {'catalog/effective_status_dec27.csv': csv_text(effective()),
            'catalog/review_81_dec27.csv': csv_text(review_rows()),
            'catalog/partial_review_dec27.csv': csv_text(follow_rows()),
            DOC:document(table)}
