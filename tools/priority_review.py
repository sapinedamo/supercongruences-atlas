"""Build the group review and the two SVG figures from the catalogue (stdlib only)."""
from collections import Counter, defaultdict
import csv
from html import escape
from pathlib import Path
import re
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


def read(stem):
    with (ROOT / 'catalog' / (stem + '.csv')).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))


groups = read('proposal_groups')
rows = read('priority_90')
by_id = {r[k]: r for r in rows for k in ('group_id', 'also_covers') if r[k]}
evidence = defaultdict(list)
for e in read('priority_90_evidence'):
    evidence[e['group_id']].append(e)
counts = Counter(r['classification'] for r in groups)
columns = ('61', '18', '11')
labels = {
    'component': 'Earlier cases at target precision',
    'lower-precision': 'Lower precision only',
    'related': 'Related work only',
    'earlier-full': 'Earlier complete result in one work',
    'earlier-explicit': 'All clauses explicit across two works',
    'combination': 'Follows from earlier results',
    'extension': 'Extension introduced in the preprint',
}
short = {
    'component': 'Earlier cases or components',
    'lower-precision': 'Lower precision only',
    'related': 'Related work only',
    'earlier-full': 'Earlier complete result',
    'earlier-explicit': 'All clauses in two earlier papers',
    'combination': 'Earlier results combined',
    'extension': 'Preprint extension',
}

# The chart groups explicitly proved statements. The register distinguishes one work from two.
series = [
    ('component', 'Some cases at full precision', '#176d73'),
    ('related', 'Related work only', '#385ab0'),
    ('lower-precision', 'Lower precision only', '#176d73'),
    ('explicit', 'Full earlier coverage', '#7357a4'),
    ('combination', 'Follows from prior results', '#7357a4'),
    ('extension', 'New extension', '#86531c'),
]


def verdict(r):
    return r['partial_scope'] or r['outcome']


def tally(key, col=None):
    if key == 'explicit':
        return tally('earlier-full', col) + tally('earlier-explicit', col)
    return sum(verdict(r) == key and (not col or r['prior_bucket'] == col) for r in rows)


def check_groups():
    assert len(groups) == 161 and len(rows) == 90 and len(by_id) == 113
    assert len({r['group_id'] for r in rows}) == 90
    assert sum(bool(r['also_covers']) for r in rows) == 23
    assert Counter(r['prior_bucket'] for r in rows) == {'61': 61, '18': 18, '11': 11}
    assert Counter(r['proposal_record'] for r in rows) == {'2612.08173v1': 79, 'other-public-preprint': 11}
    assert counts == {'proposed-proof':107, 'partial':14, 'correction':8, 'comparison':32}
    assert set(evidence) == {r['group_id'] for r in rows}
    assert [r for r in rows if r['prior_bucket'] != '11'] == read('priority_79')
    assert [e for e in read('priority_90_evidence')
            if by_id[e['group_id']]['prior_bucket'] != '11'] == read('priority_79_evidence')
    assert sum(map(len, evidence.values())) == 218
    assert len({r['group_id'] for r in rows if r['prior_bucket'] == '11' and r['proposal_record'] == '2612.08173v1'}) == 8
    for g in groups:
        assert (g['in_priority_90'] == 'yes') == (g['group_id'] in by_id)
        assert (g['in_priority_79'] == 'yes') == (g['priority_cohort'] in ('61', '18'))
        if g['priority_cohort']:
            assert g['priority_cohort'] == by_id[g['group_id']]['prior_bucket']
        else:
            assert g['group_id'] not in by_id
    keys = [r[k] for r in groups for k in ('group_id', 'also_covers') if r[k]]
    assert len(keys) == len(set(keys)) == 189
    proposals = [g for g in groups if g['classification'] == 'proposed-proof']
    assert sum(1+bool(g['also_covers']) for g in proposals) == 132
    assert Counter(g['entry_basis'] for g in proposals) == {
        'public-preprint':11, 'submitted-proof-claim':78, 'submitted-combined-coverage':1,
        'submitted-proposed-proof':13, 'submitted-atlas-input':4}
    extra = [g for g in proposals if g['in_priority_90'] == 'no']
    assert len(extra) == 17 and sum(bool(g['also_covers']) for g in extra) == 2
    register = {r['catalogue_id']:r for r in read('submitted_truncated_periods')}
    for g in extra:
        assert g['entry_basis'] in ('submitted-proposed-proof','submitted-atlas-input')
        for i in (g['group_id'],g['also_covers']):
            if i:
                assert register[i]['submitted_result_type'] == g['entry_basis']
                assert register[i]['manuscript_locator'] and register[i]['claimed_scope']
    assert sum(g['entry_basis'].startswith('submitted-') and
               g['entry_basis'] != 'submitted-atlas-input' for g in proposals) == 92
    assert set(by_id) == {r[k] for r in groups if r['in_priority_90'] == 'yes'
                          for k in ('group_id', 'also_covers') if r[k]}
    for g in groups:
        if g['in_priority_90'] == 'yes':
            assert g['classification'] == 'proposed-proof'
            assert g['also_covers'] == by_id[g['group_id']]['also_covers']
    for r in rows:
        i = r['group_id']
        refs = evidence[i]
        assert verdict(r) in labels and r['note'] and r['search_terms'], i
        assert (r['outcome'] == 'earlier-part') == (r['partial_scope'] in ('component', 'lower-precision'))
        assert len(refs) == int(r['references'])
        assert [e['date'] for e in refs] == sorted(e['date'] for e in refs)
        assert all(all(e.values()) and e['url'].startswith('https://') and e['date'] <= e['checked']
                   and e['checked'] <= '2026-12-26' for e in refs), i
        assert len({e['url'] for e in refs}) == len(refs), i
        roles = {e['role'] for e in refs}
        assert ('full' in roles) == (r['outcome'] == 'earlier-full')
        assert ('explicit-part' in roles) == (r['outcome'] == 'earlier-explicit')
        if r['outcome'] == 'earlier-explicit':
            assert i == 'AT-063' and sum(e['role'] == 'explicit-part' for e in refs) == 2
        if r['outcome'] in ('earlier-part', 'combination'):
            assert 'part' in roles
        if r['outcome'] in ('related', 'extension'):
            assert 'part' not in roles
        assert refs, i
        if r['outcome'] == 'related':
            assert roles == {'related'}
        if 'withdrawn' in roles:
            assert i == 'EXT-R26-19'
    assert sum(tally(k) for k in labels) == len(rows)
    assert [tally(k) for k in labels] == [34, 20, 28, 5, 1, 1, 1]
    assert [tally(k, '11') for k in labels] == [5, 1, 0, 4, 1, 0, 0]
    assert sum(tally(k) for k, _, _ in series) == len(rows)
    assert set(e['role'] for v in evidence.values() for e in v) == {
        'part', 'related', 'full', 'explicit-part', 'withdrawn', 'announcement', 'journal-version'}
    assert all(r['proposal_date'] and r['proposal_urls'].startswith('https://') and r['proposal_locator'] for r in rows)
    for r in rows:
        assert all(e['checked'] <= r['proposal_date'] for e in evidence[r['group_id']])


def source_url(row):
    u = row['original_url']
    return u + 'v7' if u.endswith('1803.10051') else u


def timeline(e):
    label = {'part': 'Partial', 'related': 'Related', 'full': 'Full statement',
             'explicit-part': 'Explicit subset', 'journal-version': 'Journal version',
             'announcement': 'Proof outline', 'withdrawn': 'Withdrawn · excluded'}[e['role']]
    au = e['authors'].replace('; ', ', ')
    u = e['url'].replace('(', '%28').replace(')', '%29')
    ver = e['version']
    text = f"- **{label}** · [{au}, {e['date']}]({u}) · {ver} · {e['locator'].rstrip('.')}. {e['scope']}"
    if '2610.04772' in u and e.get('group_id') == 'SUN19-076':
        text += ' [Exact display](https://arxiv.org/html/2610.04772v1#S1.Thmtheorem2).'
    if u.endswith('/pull/9907'):
        text += ' [Source commit](https://github.com/the-omega-institute/trureturing/commit/36bed987ab16b09126cc4e0c21f465cd22214bc9) · [Dossier](https://www.trureturing.org/research/sun-lowercase-turan-conjecture-52/).'
    if u.endswith('/pull/12793'):
        text += ' [Formal statement](https://the-omega-institute.github.io/trureturing-mdbook/Library/Analytic/cuisun2026legendre.html).'
    if '359579007' in u:
        text += ' [Journal version, online 5 May 2025](https://doi.org/10.1007/s11464-024-0146-x).'
    return text


def register():
    original = {r['id']: r for r in read('combined_progress') + read('supplementary_sources')}
    ms = {r['catalogue_id']: r for r in read('submitted_truncated_periods')}
    pub = defaultdict(list)
    for r in read('public_proof_history') + read('sun2019_proof_history') + read('supplementary_history'):
        pub[r['id']].append(r)
    for g in groups:
        for i in (g['group_id'], g['also_covers']):
            if not i:
                continue
            assert i in original
            if i in ms:
                assert g['entry_basis'] == ms[i]['submitted_result_type']
            else:
                assert g['entry_basis'] == 'public-preprint'
                assert any('Pineda' in e['authors'] and 'hexagonmath.org/' in e['url'] for e in pub[i])
    out = register_intro()
    for r in rows:
        i = r['group_id']
        ids_here = [i] + ([r['also_covers']] if r['also_covers'] else [])
        for j in ids_here:
            expected = {e['url'] for e in evidence[i]} if j != 'AT-010' else set()
            assert expected == {e['url'] for e in pub[j] if 'Pineda' not in e['authors']}, j
            if j in ms:
                assert ms[j]['article_url'] == r['proposal_urls']
                assert len([e for e in pub[j] if e['url'] == ms[j]['article_url']]) == 1
        sources = []
        for j in ids_here:
            s = original[j]
            target = 'TRUNCATED_PERIODS' if j.startswith('EXT-') else ('SUN2019' if j.startswith('SUN') else 'PRIORITY')
            sources.append(f"[{s['original_source']} · {s['original_number']}]({source_url(s)}) ([{j}]({target}.md#{j.lower()}))")
        topic = original[i]['topic'].replace('_',r'\_').strip('. ')
        if i == 'AT-009':
            topic = 'Liu 6.2, δ and ζ branches for all n'
        out += ['### '+i, f"**{labels[verdict(r)]}** · Cohort of {r['prior_bucket']} · {topic}", ' · '.join(sources)]
        if evidence[i]:
            out.append('\n'.join(timeline(e) for e in evidence[i]))
        else:
            out.append('No earlier matching theorem was located for these parameters. Priority is unverified.')
        if i in ms:
            assert r['proposal_record'] == '2612.08173v1'
            links = ' · '.join('[MS '+j+'](TRUNCATED_PERIODS.md#'+j.lower()+')' for j in ids_here)
            out.append('**Proposal** · [2612.08173v1, 26 Dec 2026]('+ms[i]['article_url']+') · '+ms[i]['manuscript_locator']+' · '+links)
        else:
            assert r['proposal_record'] == 'other-public-preprint'
            pp = [e for e in pub[i] if 'Pineda' in e['authors']]
            assert pp
            out.append('\n'.join('- **Programme preprint** · '+timeline(dict(e, role='full' if e['role']=='full-proof-claim' else 'part'))[2:] for e in pp))
        if i in ms or all(e['scope'] != r['note'] for e in pp):
            out.append(r['note'])
        if r['prior_bucket'] == '11':
            out.append('[Detailed statement comparison](COMPARISONS_11.md#' + i.lower() + ')')
        if i == 'SUN19-076':
            out.append('[Read Calderon’s Corollary 1.2](https://arxiv.org/html/2610.04772v1#S1.Thmtheorem2) · [Check the denominator-64 deduction](DOMB_76.md) · [Check the two exceptional primes](../tools/verify_sun2019.py)')
        if i in ('AT-025','EXT-R26-01'):
            out.append('See also the [denominator-64 comparison](DOMB_76.md). Its scope is narrower than this entire entry.')
        if i == 'AT-009':
            out.append('The prior result applies to [AT-009](PRIORITY.md#at-009) only. [AT-010](PRIORITY.md#at-010) gives the ζ statement in the same preprint.')
        out.append('Search terms · '+r['search_terms'].replace('_',r'\_')+' · [All groups](#decisions-by-group)')
    return '\n\n'.join(out)+'\n'


def breakdown():
    lines = ['| Earlier coverage | 61 | 18 | 11 | Total |',
             '| --- | ---: | ---: | ---: | ---: |']
    for k, label in labels.items():
        cells = [str(tally(k, col)) for col in columns]
        lines.append(f'| {label} | ' + ' | '.join(cells) + f' | **{tally(k)}** |')
    lines.append('| **All groups** | **61** | **18** | **11** | **90** |')
    return '\n'.join(lines)


def register_intro():
    result = ['# Priority review of 90 proposed proofs',
              '[Atlas](../README.md#priority-review) · [Last 11 in detail](COMPARISONS_11.md) · [Decisions](../catalog/priority_90.csv) · [Evidence](../catalog/priority_90_evidence.csv) · [Earlier 79](PRIORITY_79.md)',
              '**26 December 2026** · 90 groups · 113 source entries · 218 dated comparisons',
              'The original 61 had no known predecessor when listed. The next 18 were proposed completions. The final 11 completed the original priority review. These are historical groupings. The outcome in each row is the strongest earlier coverage found.',
              '![Prior coverage of the 90 groups](../assets/priority-90.svg)',
              breakdown(),
              '## Decisions by group',
              'Each ID leads to the source, the dated evidence and the programme preprint. The six groups with explicit prior coverage include five covered in one work and one in two papers. The separate deduction needs an argument to combine published results.']
    for k, label in labels.items():
        ids = ', '.join('[' + r['group_id'] + '](#' + r['group_id'].lower() + ')'
                        for r in rows if verdict(r) == k)
        result.append(f'**{label} ({tally(k)})** · ' + ids)
    result += ['## Reading the evidence',
               'The [group register](../catalog/proposal_groups.csv) pairs 22 sets of source editions and the two branches of Liu 6.2 within this review. The 113 entries therefore represent 90 groups. Some formulas overlap across groups. The groups include a remark and a new extension, so 90 is not a count of independent, previously open conjectures.',
               'An earlier case meets the requested precision for one component, prime class, weight or height. A lower-precision result matches the same quantity with fewer digits. Related work may change the weight, range or sequence. It does not establish a matched clause. When several categories apply, a full match takes precedence, followed by a matching component, then lower precision.',
               'The comparisons use the original formula and searches by number, sequence, author, parameter, cutoff and precision. Sources include arXiv, HexagonMath, author copies, journal articles and dated public formalizations. Each entry lists search terms. Reported attributions are identified when the direct text was unavailable. The Lean comparisons concern the published declarations. This review did not rebuild the Lean projects.',
               'The date by an author identifies the first record of the work located. The version field identifies the text checked. In the [evidence CSV](../catalog/priority_90_evidence.csv), date is the record date and checked is the date of that version. A theorem in a later revision cannot automatically be dated to v1. Month-only records do not order postings within that month. A journal version of the same work is not a second independent solution. A withdrawal carries no proof credit.',
               'The [302-page preprint](https://hexagonmath.org/2612.08173v1) accounts for 79 of the 90 groups, including the entry with two additional finite checks. The other 11 groups rely on separate programme preprints. This split is different from the review cohorts. Eight of the final eleven come from the 302-page paper and three from other preprints.',
               '### Scope of the original count',
               'The [programme register](../catalog/proposal_groups.csv) groups 189 entries into 161 groups. Removing 32 scope or version comparisons leaves 129 groups. Of these, 107 have proposed proofs, 14 have partial results and eight are corrections or refutations. The [17 other proposals](PROPOSED_PROOFS.md) have a separate review of scope and arithmetic. The 218 comparisons and the counts on this page cover only the original 90 groups.',
               '## Statement comparisons']
    return result


def figure(title, items):
    total = sum(v for _, v, _ in items)
    width = 552
    height = 78 + 63*len(items)
    desc = '. '.join(f'{label} {v} of {total}' for label, v, _ in items)
    xml = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
           f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="15" fill="#f8fafc" stroke="#cbd9e4"/>',
           '<g font-family="DejaVu Sans,Arial,sans-serif">']

    def text(x, y, content, size, bold=False, end=False, fill='#152e42'):
        xml.append(f'<text x="{x}" y="{y}" text-anchor="{"end" if end else "start"}" fill="{fill}" '
                   f'font-size="{size}" font-weight="{700 if bold else 400}">{escape(str(content))}</text>')

    text(23, 39, title, 24, True)
    text(529, 39, f'{total} groups', 20, True, True, '#36546a')
    xml.append('<path d="M23 58H529" stroke="#cbd9e4"/>')
    for j, (label, n, color) in enumerate(items):
        y = 89 + j*63
        text(23, y, label, 21)
        text(427, y, n, 23, True, True)
        text(529, y, f'{100*n/total:.1f}%', 20, False, True, '#405568')
        xml.append(f'<rect x="23" y="{y+12}" width="506" height="12" rx="3" fill="#dfe7ef"/>')
        xml.append(f'<rect x="23" y="{y+12}" width="{506*n/total:.2f}" height="12" rx="3" fill="{color}"/>')
    xml += ['</g>', '</svg>', '']
    result = '\n'.join(xml)
    ElementTree.fromstring(result)
    return result


def priority_chart():
    return figure('Earlier coverage', [(label, tally(k), color) for k, label, color in series])


def programme_chart():
    items = [('Proposed proofs', counts['proposed-proof'], '#176d73'),
             ('Partial results', counts['partial'], '#976020'),
             ('Corrections or refutations', counts['correction'], '#7357a4')]
    return figure('Programme scope', items)


def last_groups():
    cells = [
        ('004', 'Sun 2026, Remark 4.3', 'Li and Sun cover t = 1/2 modulo p⁷. The later paper covers the four negative arguments modulo p⁵.'),
        ('006', 'Sun 2026, 5.2', 'The Omega Institute proved both Turán inequalities by 25 Sep 2026.'),
        ('011', 'Cui–Sun 2.1', 'The Omega Institute posted the construction on 3 Oct and the Lean proof on 4 Oct 2026.'),
        ('044', 'Sun A 2.4', 'Zheng covers all three weighted pairs at p² and the unweighted sum at p³.'),
        ('050', 'Sun A 3.3', 'The Lucas property gives one digit. The proposed formula needs 3r+1 digits.'),
        ('051', 'Sun A 3.4', 'Sun and Mao cover specific multipliers at height one.'),
        ('063', 'Sun B 4.1', 'Mao gives all seven formulas across two papers.'),
        ('064', 'Sun B 4.2', 'Mao gives three p−1 values. No earlier match was located for the three at 2p−1.'),
        ('072', 'Sun B 4.10', 'Sun and Mao give unshifted cases at height one.'),
        ('073', 'Sun B 4.11', 'Sun and Mao give shifted cases at height one.'),
        ('079', 'Sun B 5.5 / AIMS 3.1', 'Mao gives the −8 sum. Mao and Ni cover both sums. Their formula also gives the higher levels.')]
    assert {'AT-'+n for n, _, _ in cells} == {r['group_id'] for r in rows if r['prior_bucket'] == '11'}
    table = ['| Original item | Earlier coverage |', '| --- | --- |']
    for n, title, what in cells:
        table.append(f'| [{title}](docs/PRIORITY_90.md#at-{n}) | {what} |')
    return '\n'.join(table)


def priority_section():
    return ['## Priority review',
            '**The priority review covers 90 of the 107 proposed proofs.** We found partial precedents for **54**, related work only for **28**, and explicit earlier coverage for **6**. One further statement follows from earlier results. One is an extension introduced in the 302-page preprint.',
            '[All 90 decisions](docs/PRIORITY_90.md#decisions-by-group) · [218 dated comparisons](catalog/priority_90_evidence.csv) · [Group data](catalog/priority_90.csv)',
            '![Of 90 groups, 34 have earlier cases at full precision, 28 have related work only, 20 have lower precision only, 6 have explicit earlier coverage, 1 follows from earlier results and 1 is an extension.](assets/priority-90.svg)',
            '<details><summary>See the counts for each review cohort</summary>\n\n' + breakdown() + '\n\n</details>',
            'The 54 partial precedents comprise **34** with at least one case at full precision and **20** at lower precision only. For the 28 with related work only, no matching earlier proof or partial result was located. That finding alone cannot establish novelty.',
            'For five groups, a single earlier work covers the full statement. For the sixth group, [Sun B 4.1](docs/PRIORITY_90.md#at-063), Mao states every formula across two papers. [Sun 2021 2.20](docs/PRIORITY_90.md#at-162) requires a deduction from earlier results. [SW-shifts](docs/PRIORITY_90.md#ext-r26-20) extends the original problem.',
            '## The last 11 groups',
            '**Five** have explicit earlier coverage, **five** have earlier cases at full precision and **one** has lower precision only. The links give dates, versions, theorem numbers and the scope of each later contribution.',
            last_groups(),
            '[Formula comparisons and checks](docs/COMPARISONS_11.md) · [Breakdown by review cohort](docs/PRIORITY_90.md) · [First 79 decisions](docs/PRIORITY_79.md)',
            'Sun A and B refer to [2004.07172v2](https://arxiv.org/abs/2004.07172v2) and [2005.02081v2](https://arxiv.org/abs/2005.02081v2). The two numbers for the Q sums refer to one group. The dated [Turán source](https://github.com/the-omega-institute/trureturing/pull/9907) resolves the former uncertainty about the order of the two proofs.']


def programme_section():
    return ['## Programme scope',
            '**107 proposed proofs** · **14 partial results** · **8 corrections or refutations**',
            '![Of 129 groups, 107 have proposed proofs, 14 have partial results and 8 are corrections or refutations.](assets/programme-scope.svg)',
            'The [programme register](catalog/proposal_groups.csv) groups 189 entries into 161 groups. Excluding 32 comparisons between scopes or editions leaves **129 result groups**. A group may cover several formulas, two editions or a remark.',
            'The 107 proposed proofs cover 132 source entries. The [302-page preprint](https://hexagonmath.org/2612.08173v1) contributes to **92** groups, including one completed with two finite checks. Other preprints account for **11**. The Atlas gives [four further derivations](docs/RECIPROCAL_SUMS.md) from the moment formulas in the preprint.',
            'The [priority review](#priority-review) covers 90 groups. The [other 17 proposals](docs/PROPOSED_PROOFS.md) have a separate review of scope and mathematical inputs, with [reproducible checks](docs/PROPOSED_PROOFS.md#finite-checks). A proposed proof records an argument at its stated scope. Correctness, peer review and priority are separate questions.']


def outputs():
    check_groups()
    return {'docs/PRIORITY_90.md': register(), 'assets/priority-90.svg': priority_chart(),
            'assets/programme-scope.svg': programme_chart()}
