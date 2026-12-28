"""Two six-paper deposits for the 18 entries left partial at R5."""
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOI = 'https://doi.org/10.5281/zenodo.25699830'
DOI2 = 'https://doi.org/10.5281/zenodo.25704917'
DOC = 'docs/SUN_SIX_DEC27.md'
DATE = '2026-12-27'
IDS = {'SUN19-006','SUN19-017','SUN19-026','SUN19-031',
       'SUN19-048','SUN19-061','DUAL-04','DUAL-06'}
SECOND = {'SUN19-023', 'SUN19-030', 'SUN19-032', 'SUN19-049', 'SUN19-067', 'SUN19-074'}
PENDING = {
    'SUN19-078': ('Sun 78', 'Prove the normalized Domb dilation for the original weight. This requires exact vanishing of the corrections, convergence in the negative-sign case and uniform control including 3 and 5.'),
    'EXT-R26-24': ('Almkvist–Zudilin, IV-C / 1.1', 'Show that the only positive integer n satisfying a(3n) = a(n) is n = 1.'),
    'EXT-R26-21': ('SW-unit (Swisher extension)', 'Prove that 9 times the sum of the inverse squares from 1 to floor(p/3) is nonzero modulo p for every prime p ≡ 5 (mod 6).'),
    'EXT-R26-23': ('Beckwith et al. 1.6', 'Settle the remaining nontrivial coloured-partition congruences in the zero and negative sectors. Bounds on possible exceptions still allow exceptions.'),
}
MIRROR = ROOT / 'tools/sun_six_dec27/release'


def read(stem):
    with (ROOT / 'catalog' / (stem + '.csv')).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))


first = read('sun_six_preprints')
second = read('sun_additional_preprints')
papers = first + second
paper_map = {p['paper']:p for p in papers}
links = read('sun_six_conjecture_links') + read('sun_additional_conjecture_links')
by_id = {row['id']: row for row in links}
r5 = read('effective_status_r5')
old_review = read('review_81')
old_partial = read('partial_review_30')


def effective(*, dec27=False):
    rows = []
    for old in r5:
        row = dict(old)
        row['r5_status'] = old['status']
        row['r5_basis'] = old['basis']
        link = by_id.get(old['id'])
        row['six_paper'] = link['paper'] if link else ''
        row['six_identifier'] = link['identifier'] if link else ''
        row['six_deposit_status'] = link['deposit_status'] if link else ''
        row['six_code_doi'] = link['code_doi'] if link else ''
        if link:
            row['status'] = 'complete-candidate'
            row['basis'] = '27 December 2026 series ' + link['paper'] + ' · ' + link['deposit_status'] + '. Complete proof candidate pending independent review.'
        if old['id'] in SECOND:
            if dec27:
                row['six_deposit_status'] = 'Under review'
                row['basis'] = '27 December 2026 series ' + link['paper'] + ' · Under review. Complete proof candidate pending independent review.'
            else:
                row['basis'] = '28 December 2026 series ' + link['paper'] + ' · Published. Complete proof candidate pending independent review.'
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
            row.update(status='proposed-proof', paper='Sun series '+link['paper']+', '+link['locator'],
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
    assert len(first) == len(second) == 6 and len(paper_map) == len({p['identifier'] for p in papers}) == 12
    assert [sum(int(p['prepared_pages']) for p in batch) for batch in (first, second)] == [115, 134]
    assert all(p['deposit_status'] == 'Published' and p['public_date'] and p['code_doi'] == DOI for p in first)
    for p in second:
        assert p['code_doi'] == DOI2 and p['hexagon_url'] == hexagon(p)
        assert p['deposit_status'] == 'Published' and p['public_date'] == '2026-12-28'
        assert (p['deposit_status'] == 'Published') == bool(p['public_date'])
        data = (ROOT / p['pdf']).read_bytes()
        assert data.startswith(b'%PDF-') and hashlib.sha256(data).hexdigest() == p['sha256'], p['pdf']
    assert len(links) == len(by_id) == 14 and set(by_id) == IDS | SECOND
    pmap = {p['paper']:p for p in papers}
    assert all(r['identifier'] == pmap[r['paper']]['identifier'] and r['deposit_status'] == pmap[r['paper']]['deposit_status'] and r['coverage'] == 'complete-candidate' and r['priority_note'] and r['locator'] and r['code_doi'] == pmap[r['paper']]['code_doi'] for r in links)
    assert all(r['status'] == 'partial' for r in r5 if r['id'] in by_id)
    assert all(r['status'] == 'partial' for r in old_review if r['id'] in by_id)
    assert all(r['status'] == 'partial' for r in old_partial if r['id'] in by_id)
    new = effective()
    assert len(r5) == len(new) == len({x['id'] for x in new}) == 453
    assert {old['id'] for old,row in zip(r5,new) if old['status'] != row['status']} == IDS | SECOND
    counts = Counter(x['status'] for x in new)
    assert counts['complete-candidate'] == 90 and counts['partial'] == 96
    assert set(PENDING) == {r['id'] for r in follow_rows() if r['status'] == 'partial'}
    assert len(project()) == 18 and set(by_id) | set(PENDING) == {r['id'] for r in old_review if r['status']=='partial' and r['cohort']!='additional'}
    assert {r['id'] for r in links if r['code_doi'] == DOI2} == SECOND
    for key in SECOND:
        paper = pmap[by_id[key]['paper']]
        assert paper['scope'] == 'Sun ' + str(int(key[-3:]))
    batch = [r for r in review_rows() if r['cohort'] != 'additional']
    assert len(batch) == 81 and Counter(r['status'] for r in batch) == {'proposed-proof':51,'partial':4,'unresolved':13,'refuted':11,'prior-full':1,'scope':1}
    assert Counter(r['status'] for r in follow_rows()) == {'proposed-proof':26,'partial':4}
    verify_mirror()


def counts_table(table, rows=None):
    import r5_release as historical
    if rows is None:
        rows = effective(dec27=True)
    groups = [[x for x in rows if x['catalogue']=='main'],
              [x for x in rows if x['catalogue']=='supplementary'],
              rows,[x for x in rows if x['id'].startswith('SUN19-')]]
    counts = [Counter(x['status'] for x in g) for g in groups]
    return table(['Current evidence status','Main (411)','Supplement (42)','All (453)','Sun 2019 (100)'],
                 [[v,*[c[k] for c in counts]] for k,v in historical.statuslabels.items()] + [['**Total**',*[len(g) for g in groups]]])


def hexagon(p):
    return 'https://hexagonmath.org/' + p['identifier'] + 'v1'


def project(*, dec27=False):
    """One row per problem, even when a manuscript answers several."""
    rows = []
    for old in r5:
        key = old['id']
        if key not in by_id and key not in PENDING:
            continue
        link = by_id.get(key, {})
        p = paper_map.get(link.get('paper'), {})
        label, gap = PENDING.get(key, ('', ''))
        if not label:
            label = ('Sun ' if key.startswith('SUN19') else 'Dual ') + old['original_number']
        rows.append(dict(id=key, problem=label, source=old['original_url'],
                         coverage=link.get('coverage', 'partial'), paper=p.get('paper',''),
                         deposit_status='Under review' if dec27 and key in SECOND else p.get('deposit_status',''),
                         locator=link.get('locator',''),
                         hexagon_url=hexagon(p) if p else '', pdf=p.get('pdf',''),
                         code_doi=p.get('code_doi',''), remaining=gap))
    return rows


def paper_table(table, group, prefix=''):
    rows = []
    for p in group:
        version = p['identifier'] + 'v1'
        title = p['paper'] + ' · ' + p['title']
        if p.get('pdf'):
            title += ' [PDF](' + prefix + p['pdf'] + ')'
        rows.append([p['scope'], title, '[' + version + '](' + hexagon(p) + ')',
                     p['deposit_status'], p['prepared_pages']])
    return table(['Scope','Preprint','HexagonMath','Status','Pages'], rows)


def pending_table(table):
    return table(['Open entry', 'Remaining problem'],
                 [['[' + label + '](' + next(x['original_url'] for x in r5 if x['id']==key) + ')', gap]
                  for key, (label, gap) in PENDING.items()])


def deposits(table, prefix='', *, dec27=False):
    # The dated concordance preserves the original moderation state.
    group = [dict(p, deposit_status='Under review') for p in second] if dec27 else second
    note = ('Santiago Pineda Montoya and Vedran Menđušić · 27 December 2026 (Bogotá). '
            'HexagonMath compiled the six new manuscripts and reserved their v1 identifiers. '
            'The **134 pages** are available here under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). '
            'The HexagonMath links for papers under review may remain unavailable until moderation is complete.'
            if dec27 else
            'Santiago Pineda Montoya and Vedran Menđušić · HexagonMath published all six preprints on '
            '28 December 2026. The **134 pages** are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).')
    return [
        '## Six new Sun preprints',
        note,
        paper_table(table, group, prefix),
        '[Computational supplement · Zenodo 10.5281/zenodo.25704917](' + DOI2 + ') · '
        '[PDF checksums and metadata](' + prefix + 'catalog/sun_additional_preprints.csv) · '
        '[Theorems and prior work](' + prefix + 'catalog/sun_additional_conjecture_links.csv)',
        '## Six Sun manuscripts (27 December 2026)',
        'HexagonMath lists all six earlier papers as published. Their 115 prepared pages cover eight entries. '
        'Paper V treats Sun 48 and both dual-sequence conjectures.',
        paper_table(table, first, prefix),
        '[Computational supplement · Zenodo 10.5281/zenodo.25699830](' + DOI + ') · '
        '[First code archive](' + prefix + 'tools/sun_six_dec27/) · '
        '[First six preprints](' + prefix + 'catalog/sun_six_preprints.csv) · '
        '[Eight-entry concordance](' + prefix + 'catalog/sun_six_conjecture_links.csv)']


def opening(table, link):
    validate()
    return ['## The 18-entry project',
        '**14 complete proof candidates and 4 partial results** across the 18 entries left partial at R5. '
        'The first six preprints cover eight entries and the six new papers cover another six. '
        'The two series total 249 prepared pages. Coverage records the scope claimed by the authors. Independent verification remains open.',
        '[All 18 entries](catalog/project_18.csv) · [Theorems, earlier work and open questions](' + DOC + ') · [Manuscript index](papers/README.md)',
        *deposits(table),
        '## Four open entries',
        pending_table(table),
        '## Current catalogue status (27 December 2026)',
        counts_table(table),
        'The 453 catalogue IDs and earlier attributions are unchanged. The two series move twelve Sun 2019 entries and two supplementary entries from partial results to complete proof candidates. '
        'In the 81-entry selection there are **51 proposed proofs, 4 partial results, 13 unresolved entries, 11 entries with refuted clauses, one earlier solution and one domain issue**. '
        'Of the original 29 partial entries in that selection, 25 now have full-scope arguments. The 30-entry follow-up also includes AIMS 5.34.',
        '[Current evidence ledger (453 IDs)](catalog/effective_status_dec27.csv) · [Current 81-entry review](catalog/review_81_dec27.csv) · [Current 30-entry follow-up](catalog/partial_review_dec27.csv). Historical summaries below retain their original scope.']


def review_notice():
    return ('> **27 December 2026 update.** The [two series](SUN_SIX_DEC27.md) cover fourteen of the eighteen entries left partial at R5. '
            'The current 81-entry selection has 51 proposed proofs and four partial results. '
            'See the [current review](../catalog/review_81_dec27.csv) and [18-entry register](../catalog/project_18.csv). '
            'The original R5 assessment follows.\n\n')


def document(table):
    lines = ['# Two six-paper series and the 18-entry project',
        '> **Snapshot of 27 December 2026.** On 28 December [all six later preprints](../README.md#six-new-sun-preprints) and [Sun 78](SUN78_R16.md) became public. See the [current register](../catalog/project_18.csv).',
        '[Atlas](../README.md) · [Manuscripts](../papers/README.md) · [Project register](../catalog/project_18_dec27.csv) · [Evidence ledger](../catalog/effective_status_dec27.csv)',
        'These 18 entries were partial in the R5 review. Twelve preprints now present full arguments for fourteen entries, with four remaining partial. Each original entry counts once. Roman numerals identify papers within the atlas.',
        *deposits(table, '../', dec27=True),
        '## Exact source-entry concordance',
        table(['Catalogue ID','Paper and locator','Scope of the proof candidate','Earlier credit and inputs'],
              [[x['id'],x['paper']+' · '+x['locator'],x['scope'],x['priority_note']] for x in links]),
        'The two dual-sequence IDs refer to Z.-W. Sun, [arXiv:1512.00712v5](https://arxiv.org/abs/1512.00712v5). Twelve further covered entries belong to [Open conjectures on congruences](https://doi.org/10.3969/j.issn.0469-5097.2019.01.01). A full-scope manuscript may use established results or supply alternative arguments. These counts do not establish priority.',
        '## Four open entries', pending_table(table),
        '## Current balance', counts_table(table),
        'The 81-entry selection has 51 proposed proofs, 4 partial results, 13 unresolved entries, 11 entries with refuted clauses, one earlier solution and one domain issue. The 30-entry follow-up includes 26 proposed proofs and 4 partial results.',
        '## Reproducibility',
        'Papers VII–XII cite [the second archive](' + DOI2 + '). It contains the 32 Python checks, C++ recomputations and CUDA programs and records. Download Series_checks_1.0.0.zip from Zenodo and follow its README. The ZIP SHA-256 is `1d6bad90950315e06c3a6446bf1ff0810665acb585ce1f42ae773076d13f75c7`.',
        '```sh\npython3 -m pip install -r requirements.txt\npython3 replay.py --integrity-only\npython3 replay.py --jobs 3\n```',
        'Papers I–VI cite [the first archive](' + DOI + '). The [repository mirror](../tools/sun_six_dec27/release/) contains all 73 files, including 31 reference programs, records and checksums.',
        '```sh\ncd tools/sun_six_dec27/release\npython3 -m pip install -r requirements.txt\npython3 run_all.py --integrity-only\npython3 run_all.py --jobs 3\n```',
        'The manuscripts combine human writing with AI-assisted exploration, drafting and computation. Human understanding and review covered parts of the arguments. Neither the finite checks nor preprint publication certifies the general proofs.']
    return '\n\n'.join(lines)+'\n'


def outputs(table):
    validate()
    return {'catalog/effective_status_dec27.csv': csv_text(effective(dec27=True)),
            'catalog/review_81_dec27.csv': csv_text(review_rows()),
            'catalog/partial_review_dec27.csv': csv_text(follow_rows()),
            'catalog/project_18.csv': csv_text(project(dec27=True)),
            DOC:document(table)}

