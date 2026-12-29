"""Validate the 26 December 2026 crosswalk with Python 3.10+, standard library."""
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'catalog'


def read(name):
    with (DATA / (name + '.csv')).open(encoding='utf-8', newline='') as stream:
        result = list(csv.DictReader(stream))
    assert result and all(None not in row and None not in row.values() for row in result), name
    return result


def index(name, key='id'):
    rows = read(name)
    result = {r[key]: r for r in rows}
    assert len(result) == len(rows), name
    return result


def main():
    combined = index('combined_progress')
    sun = index('sun2019_progress')
    atlas = index('public_progress')
    submitted = index('submitted_truncated_periods', 'catalogue_id')
    witnesses = index('clause_checks')
    pending = index('pending_209')
    reviewed = index('review_230')
    left = index('unlinked')
    matrix = index('sun2019_papers')
    assert set(sun) == set(matrix) == {f'SUN19-{n:03d}' for n in range(1, 101)}
    assert set(atlas) == {f'AT-{n:03d}' for n in range(1, 312)}
    assert set(combined) == set(sun) | set(atlas)
    assert len(pending) == 209 and len(set(pending) & set(sun)) == 79
    assert set(reviewed) == set(pending) | set(sun)
    assert len(reviewed) == 230
    assert all(r['statement_comparison'] and r['topic'] for r in reviewed.values())
    assert len(submitted) == 168 and len(set(submitted) & set(combined)) == 144
    assert len(witnesses) == 27 and set(witnesses) <= set(pending)
    assert set(left) == {i for i, r in combined.items()
                         if r['combined_evidence_status'] == 'no-public-or-submission-match'}
    assert set(left) <= set(pending)
    assert all((ROOT / w['script']).is_file() for w in witnesses.values())
    indexed_papers = set(re.findall(r'\[(2612\.\d+v\d+)\]', (ROOT / 'papers/README.md').read_text(encoding='utf8')))
    # The original Sun 2019 matrix has a fixed 24-paper historical scope.
    papers = set(next(iter(matrix.values()))) - {'id', 'topic'}
    assert len(papers) == 24 and papers <= indexed_papers
    pid_ms = '2612.08173v1'
    assert pid_ms in papers
    assert all(r['article_url'] == 'https://hexagonmath.org/' + pid_ms for r in submitted.values())
    history = defaultdict(list)
    for file, group in [('public_proof_history', atlas), ('sun2019_proof_history', sun)]:
        for row in read(file):
            assert row['id'] in group and row['url'].startswith('https://'), row
            assert all(row[k] for k in ('date', 'role', 'authors', 'locator', 'scope', 'version')), row
            history[row['id']].append(row)
    for i, row in combined.items():
        view = (atlas if i in atlas else sun)[i]
        assert view['status'] == row['public_status']
        assert view['combined_evidence_status'] == row['combined_evidence_status']
        assert (i in pending) == (row['baseline_209'] == 'yes')
        assert (i in pending) == (row['baseline_status'] == 'no-public-or-submission-match')
        assert (i in submitted) == bool(row['submitted_status'])
        assert (i in witnesses) == bool(row['arithmetic_check'])
        for subset in (pending, reviewed, left):
            if i in subset:
                assert all(row[k] == v for k, v in subset[i].items()), i
        assert sum(e['url'].endswith(pid_ms) for e in history[i]) == int(i in submitted)
        dates = [e['date'] for e in history[i]]
        assert dates == sorted(dates) and int(row['history_record_count']) == len(dates), i
        assert bool(dates) == (row['public_status'] != 'no-confirmed-match'), i
        full = [e for e in history[i] if e['role'] in ('full-proof-claim', 'refutation-claim', 'coverage-completed')]
        if full:
            for k in ('authors', 'url', 'date'):
                assert row['earliest_full_claim_' + k] == full[0][k], i
        else:
            assert not row['earliest_full_claim_url'], i
        if i in sun:
            assert set(matrix[i]) == papers | {'id', 'topic'}
            assert (bool(matrix[i][pid_ms]) and not matrix[i][pid_ms].startswith('Context only')) == (i in submitted)
            for e in history[i]:
                pid = e['url'].split('/')[-1]
                if pid in papers:
                    assert e['locator'] in matrix[i][pid], (i, pid)
    for path, group in [('PRIORITY', atlas), ('SUN2019', sun),
                        ('TRUNCATED_PERIODS', submitted), ('CHECKS', witnesses)]:
        doc = (ROOT / 'docs' / (path + '.md')).read_text(encoding='utf8')
        anchors = re.findall(r'^### ((?:AT|SUN19|EXT-R26)-\d+)$', doc, re.M)
        assert set(anchors) == set(group) and len(anchors) == len(group), path
    for group in (combined, sun, pending):
        print(len(group), dict(Counter(r['combined_evidence_status'] for r in group.values())))
    print('History records', sum(map(len, history.values())))
    print('Previously unmatched entries with new evidence', len(pending) - len(left))
    print('No linked evidence', len(left))
    import priority_review
    proposals = [g for g in priority_review.groups if g['classification'] == 'proposed-proof']
    additional = {g['group_id']:g for g in proposals if g['in_priority_90'] == 'no'}
    note = (ROOT / 'docs/PROPOSED_PROOFS.md').read_text(encoding='utf8')
    documented = re.findall(r'^\| .*?\[((?:AT|EXT-R26)-\d+)\].*? \| (\d+) \|$', note, re.M)
    assert len(documented) == 17 and {i for i, n in documented} == set(additional)
    assert sum(int(n) for i,n in documented) == 5710
    supplementary = read('supplementary_history')
    for g in additional.values():
        for i in filter(None,(g['group_id'],g['also_covers'])):
            role = g['entry_basis'].removeprefix('submitted-')
            hist = history[i] if i in combined else [e for e in supplementary if e['id'] == i]
            assert [e['role'] for e in hist if e['url'].endswith(pid_ms)] == [role], i
            if i in combined:
                expected = 'atlas-proposed-proof' if role == 'atlas-input' else 'public-proposed-proof'
                assert combined[i]['combined_evidence_status'] == expected, i
                assert combined[i]['submitted_scope'] == submitted[i]['claimed_scope']
                assert combined[i]['submitted_manuscript_locator'] == submitted[i]['manuscript_locator']
    print('Validated 107 proposed proofs, including 17 groups with a separate scope review.')
    for path, body in priority_review.outputs().items():
        assert (ROOT / path).read_text(encoding='utf8') == body, path
    print('Validated the 90-group review, its evidence, and both figures.')
    import review_81
    review_81.validate()
    print('Validated the separate review of 81 entries and two additional records.')
    import r5_release
    r5_release.validate()
    assert {p['identifier'] for p in r5_release.papers} <= indexed_papers
    print('Validated the R5 statement crosswalk and effective evidence ledger.')
    import sun_six_release as six
    import render_readme
    six.validate()
    import sun78_release as sun78
    historic = six.outputs(render_readme.table)
    historic['catalog/project_18_dec27.csv'] = historic.pop('catalog/project_18.csv')
    for path, body in historic.items():
        assert (ROOT / path).read_text(encoding='utf8') == body, path
    print('Validated the 27 December historical register and code mirror.')
    sun78.validate()
    for path, body in sun78.outputs(render_readme.table).items():
        assert (ROOT / path).read_text(encoding='utf8') == body, path
    print('Validated R16: 15 complete proof candidates, 3 partial results, 13 public preprints. All 35 Sun 2019 candidates have public preprints.')
    import sun_recovery_release as recovery
    recovery.validate()
    for path, body in recovery.outputs(render_readme.table).items():
        assert (ROOT / path).read_text(encoding='utf8') == body, path
    print('Validated recovery series: six compiled submissions, 37 crosswalk records and 453 evidence records.')
    print('All catalogue consistency checks passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions to run the validation.')
    main()
