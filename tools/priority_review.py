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
rows = read('priority_79')
by_id = {r[k]: r for r in rows for k in ('group_id', 'also_covers') if r[k]}
evidence = defaultdict(list)
for e in read('priority_79_evidence'):
    evidence[e['group_id']].append(e)
counts = Counter(r['classification'] for r in groups)
columns = ('61', '18')
labels = {
    'component': 'Earlier result for part of the target',
    'lower-precision': 'Earlier result at lower precision only',
    'related': 'Related work only',
    'earlier-full': 'Earlier full proof located',
    'combination': 'Covered by earlier results together',
    'extension': 'Extension introduced in the preprint',
}
short = {
    'component': 'Earlier cases or components',
    'lower-precision': 'Lower precision only',
    'related': 'Related work only',
    'earlier-full': 'Earlier complete result',
    'combination': 'Earlier results combined',
    'extension': 'Preprint extension',
}


def verdict(r):
    return r['partial_scope'] or r['outcome']


def tally(key, col=None):
    return sum(verdict(r) == key and (not col or r['prior_bucket'] == col) for r in rows)


def check_groups():
    assert len(groups) == 161 and len(rows) == 79 and len(by_id) == 101
    assert len({r['group_id'] for r in rows}) == 79
    assert sum(bool(r['also_covers']) for r in rows) == 22
    assert Counter(r['prior_bucket'] for r in rows) == {'61': 61, '18': 18}
    assert Counter(r['proposal_record'] for r in rows) == {'2612.08173v1': 71, 'other-public-preprint': 8}
    assert counts == dict(complete=90, partial=14, conditional=17, correction=8, comparison=32)
    assert set(evidence) <= {r['group_id'] for r in rows}
    keys = [r[k] for r in groups for k in ('group_id', 'also_covers') if r[k]]
    assert len(keys) == len(set(keys)) == 189
    assert counts['conditional'] == 13 + sum(r['entry_basis'] == 'submitted-conditional-input' for r in groups)
    assert set(by_id) == {r[k] for r in groups if r['in_priority_79'] == 'yes'
                          for k in ('group_id', 'also_covers') if r[k]}
    for g in groups:
        if g['in_priority_79'] == 'yes':
            assert g['classification'] == 'complete'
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
        assert ('part' in roles) == (r['outcome'] in ('earlier-part', 'combination'))
        assert refs, i
        if r['outcome'] == 'related':
            assert roles == {'related'}
        if 'withdrawn' in roles:
            assert i == 'EXT-R26-19'
    assert sum(tally(k) for k in labels) == len(rows)
    assert [tally(k) for k in labels] == [29, 19, 28, 1, 1, 1]
    assert all(r['proposal_date'] and r['proposal_urls'].startswith('https://') and r['proposal_locator'] for r in rows)
    for r in rows:
        assert all(e['checked'] <= r['proposal_date'] for e in evidence[r['group_id']])


def source_url(row):
    u = row['original_url']
    return u + 'v7' if u.endswith('1803.10051') else u


def timeline(e):
    label = {'part': 'Partial', 'related': 'Related', 'full': 'Full statement',
             'withdrawn': 'Withdrawn · excluded'}[e['role']]
    au = e['authors'].replace('; ', ', ')
    u = e['url'].replace('(', '%28').replace(')', '%29')
    ver = e['version']
    text = f"- **{label}** · [{au}, {e['date']}]({u}) · {ver} · {e['locator'].rstrip('.')}. {e['scope']}"
    if '2610.04772' in u and e.get('group_id') == 'SUN19-076':
        text += ' [Exact display](https://arxiv.org/html/2610.04772v1#S1.Thmtheorem2).'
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
    out = ['# Priority review of 79 grouped proposals',
           '[Atlas and charts](../README.md#priority-review) · [Group decisions](../catalog/priority_79.csv) · [Evidence](../catalog/priority_79_evidence.csv) · [All programme groups](../catalog/proposal_groups.csv)',
           '**26 December 2026.** The previous lists contained 61 and 18 proposals. The first contained complete proposals without a known predecessor. The second contained proposed completions. These are historical labels. Each row below gives the current assessment.',
           '## What changed',
           '![Reclassification of the 61 and the 18](../assets/priority-79.svg)',
           'A component can be one branch, one weight, one height or a term of a longer identity at the requested precision. The lower-precision category requires a match on the quantity itself, possibly on a smaller domain. Related work uses a different quantity, weight, cutoff or hypothesis. A general method alone does not transfer priority for a specific formula.',
           '## Decisions by group',
           'The links in each row lead to the source numbers, earliest located contributions, subsequent work and the scope of the proposal. The totals count each group once.']
    def ids(selection):
        return ', '.join('[' + r['group_id'] + '](#' + r['group_id'].lower() + ')' for r in selection) or '—'
    t = ['| Current assessment | From 61 | From 18 | Total |','| --- | --- | --- | ---: |']
    for k, label in labels.items():
        cells = [ids(r for r in rows if r['prior_bucket'] == col and verdict(r) == k) for col in columns]
        t.append(f'| {label} | {cells[0]} | {cells[1]} | {tally(k)} |')
    t.append('| **Groups** | **61** | **18** | **79** |')
    out += ['\n'.join(t), '## Reading the evidence',
            'The audit covers **101 catalogue entries**. There are 21 pairs across editions and one pair of branches of Liu 6.2. The grouping follows the earlier count, preserving differences in prime ranges and precision. Some groups overlap in individual formulas. SW-shifts is a question introduced in the 302-page preprint. These counts therefore do not measure distinct open problems.',
            'The starting point is the original formula. Searches used the number, author, named sequence, alternative notation, base, weight and precision, with backward checks of cited theorems. Sources include arXiv, HexagonMath, journal sites and author copies. Each entry records identifying search terms. They are search aids, not an exhaustive search log.',
            'Author links are ordered by the first public record of the work located in this review. The version field identifies the text used for the scope comparison. An earlier deposit does not date a particular clause unless the clause is verified in that version. Month-only and year-only dates leave finer ordering open. Reported attributions and indexed statements are marked where a direct display was unavailable. The same paper can appear under several groups, or as both preprint and journal version. A withdrawal carries no proof credit.',
            'The [302-page preprint](https://hexagonmath.org/2612.08173v1) of 26 December 2026 accounts for [71 groups](TRUNCATED_PERIODS.md), including the entry requiring finite checks. The other eight groups are covered by separate public preprints. Submission, code release and public posting of a proof are separate events. Proof verification and priority are separate questions. An unsuccessful search cannot establish novelty.',
            '### Scope of the original count',
            'The [grouping file](../catalog/proposal_groups.csv) maps 189 programme entries to 161 groups after 28 pairings. Of these, 32 are comparisons or differences between versions. The 129 other groups include 90 complete proposals, 14 partial results, 17 conditional results (13 dependent proposals and four catalogue deductions), and eight corrections or refutations. The 79 reviewed here are a subset of the 90. This classification describes the scope of the proposal even where a predecessor is now known.',
            'The other eleven complete groups are ' + ', '.join('[' + g['group_id'] + '](PRIORITY.md#' + g['group_id'].lower() + ')' for g in groups if g['classification']=='complete' and g['in_priority_79']=='no') + '. Their priority was outside this review.',
            '## Statement comparisons']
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
        out += ['### '+i, f"**{labels[verdict(r)]}** · Original list of {r['prior_bucket']} · {topic}", ' · '.join(sources)]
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
        out.append(r['note'])
        if i == 'SUN19-076':
            out.append('[Read Calderon’s Corollary 1.2](https://arxiv.org/html/2610.04772v1#S1.Thmtheorem2) · [Check the denominator-64 deduction](DOMB_76.md) · [Check the two exceptional primes](../tools/verify_sun2019.py)')
        if i in ('AT-025','EXT-R26-01'):
            out.append('See also the [denominator-64 comparison](DOMB_76.md). Its scope is narrower than this entire entry.')
        if i == 'AT-009':
            out.append('The prior result applies to [AT-009](PRIORITY.md#at-009) only. [AT-010](PRIORITY.md#at-010) gives the ζ statement in the same preprint.')
        out.append('Search terms · '+r['search_terms'].replace('_',r'\_')+' · [All groups](#decisions-by-group)')
    return '\n\n'.join(out)+'\n'
class Figure:
    def __init__(self, h, title, desc):
        self.items = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
            f'<rect width="960" height="{h}" fill="#f5f8fb" rx="15"/>',
            '<g font-family="DejaVu Sans,Arial,sans-serif">']

    def text(self, x, y, t, size=17, weight=400, color='#142e43', align='start'):
        self.items.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-weight="{weight}" font-size="{size}" fill="{color}">{escape(str(t))}</text>')

    def bar(self, x, y, w, h, color, r=4):
        if w:
            self.items.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="{h}" rx="{r}" fill="{color}"/>')

    def render(self):
        xml = '\n'.join(self.items + ['</g>', '</svg>', ''])
        ElementTree.fromstring(xml)
        return xml


def priority_chart():
    f = Figure(410, 'Priority review of 79 grouped proposals',
               '. '.join(f'{s} {tally(k)}' for k, s in labels.items()))
    f.text(28, 40, 'What earlier work covered', 27, 700)
    f.text(930, 38, '79 GROUPS', 16, 700, '#445e70', 'end')
    f.text(28, 73, 'Bars show group counts on the same scale. The two colours track the original lists.', 17)
    f.bar(32, 97, 14, 14, '#146c73')
    f.text(55, 110, '61 initially without a known predecessor', 16, 700, '#125962')
    f.bar(492, 97, 14, 14, '#5863ab')
    f.text(515, 110, '18 initially classified as completions', 16, 700, '#414d93')
    for x, t in [(727, 'From 61'), (818, 'From 18'), (908, 'Total')]:
        f.text(x, 148, t, 15, 700, '#425969', 'middle')
    for j, k in enumerate(labels):
        y = 176 + 38*j
        a, b = (tally(k, col) for col in columns)
        if j % 2 == 0:
            f.bar(14, y-23, 932, 35, '#e9eff5', 5)
        f.text(29, y, labels[k], 16, 500)
        f.bar(373, y-13, 10.2*a, 14, '#146c73', 2)
        f.bar(373+10.2*a, y-13, 10.2*b, 14, '#5863ab', 2)
        for x, val, color in [(727, a, '#125962'), (818, b, '#414d93'), (908, a+b, '#142e43')]:
            f.text(x, y, val, 18, 700, color, 'middle')
    f.text(29, 398, 'Related work alone leaves priority open. MS denotes HexagonMath 2612.08173v1.', 15, 400, '#455c70')
    return f.render()


def programme_chart():
    series = [('complete', 'Complete proposals', '#146c73'),
              ('conditional', 'Conditional results', '#5863ab'),
              ('partial', 'Partial results', '#b8641e'),
              ('correction', 'Corrections or refutations', '#596c81')]
    total = sum(counts[k] for k, _, _ in series)
    f = Figure(314, 'Scope of the 129 programme groups',
               '. '.join(f'{name} {counts[k]}' for k, name, _ in series))
    f.text(28, 40, 'Scope of the programme', 27, 700)
    f.text(930, 38, f'{total} GROUPS', 16, 700, '#445e70', 'end')
    f.text(28, 73, 'A complete proposal can overlap earlier work. The priority review covers 79 of the 90.', 17)
    for j, (k, name, color) in enumerate(series):
        y = 116 + j*45
        value = counts[k]
        f.text(29, y, name, 17, 500)
        f.bar(300, y-16, 440, 18, '#e1e9f1')
        f.bar(300, y-16, 440*value/counts['complete'], 18, color)
        f.text(812, y, value, 20, 700, '#142e43', 'end')
        f.text(925, y, f'{100*value/total:.1f}%', 17, 500, '#425969', 'end')
    f.text(29, 292, 'Excludes 32 scope comparisons. Conditional results include four catalogue deductions.', 16, 400, '#455c70')
    return f.render()


def priority_section():
    return [
        '## Priority review',
        '**79 grouped proposals** · [Decision and references for every group](docs/PRIORITY_79.md#decisions-by-group) · [Data](catalog/priority_79.csv) · [Dated evidence](catalog/priority_79_evidence.csv)',
        'The previous count put 61 proposals in the list without a known predecessor and 18 in the list of proposed completions. Comparing each formula, prime range, cutoff and modulus changed that picture. We grouped 101 entries into 79 proposals by pairing 21 sets of source versions and counting both branches of Liu 6.2 once.',
        '![Earlier partial results in 48 groups, related work only in 28, and three separate cases](assets/priority-79.svg)',
        '**48 groups have partial precedents.** These include 31 of the original 61 and 17 of the original 18. In 29, an earlier result reaches the target precision for a case or component. In 19, the earlier work reaches a lower precision only. For **28 other groups** we found related work but no matching earlier partial or complete solution. An auxiliary formula or an unweighted sum does not establish the conjecture itself.',
        '- **Earlier full proof** · [Sun 2020 C 3.5 and AIMS 6.5](docs/PRIORITY_79.md#at-121) are one result. [Guo-Shuai Mao’s Theorem 1.2 and Remark 1.3](https://doi.org/10.1007/s11464-024-0146-x) cover both prime classes. The 302-page preprint gives a later derivation.\n'
        '- **Earlier results combined** · [Sun 2021 2.20](docs/PRIORITY_79.md#at-162) follows from earlier split formulas, finite differences and two known sums, with a direct check at 5.\n'
        '- **Partial proof clarified** · [Calderon, Corollary 1.2](https://arxiv.org/html/2610.04772v1#S1.Thmtheorem2) cites [Sun 2019 No. 76](docs/PRIORITY_79.md#sun19-076) but states only the ordinary sum for p > 5. The [denominator-64 deduction](docs/DOMB_76.md) is a separate argument from public inputs.\n'
        '- **Extension** · [SW-shifts](docs/PRIORITY_79.md#ext-r26-20) is a question introduced in the 302-page preprint. The preprint expressly declines priority for the unshifted [E.3](docs/PRIORITY_79.md#ext-r26-18) and [F.3](docs/PRIORITY_79.md#ext-r26-19).',
        '**Public record.** The [302-page preprint](https://hexagonmath.org/2612.08173v1) of 26 December 2026 accounts for 71 groups, including one requiring two extra finite checks. The other eight have separate public preprints. A dated proposal is evidence of a claim. Correctness and historical priority require separate checks.',
        '[Programme chart](#programme-scope) · [What counts as partial](docs/PRIORITY_79.md#reading-the-evidence) · [How to read the tables](#how-to-read-the-proposals)'
    ]


def programme_section():
    return [
        '## Programme scope',
        '![Of 129 programme groups, 90 have complete proposals, 17 are conditional, 14 are partial and 8 are corrections or refutations](assets/programme-scope.svg)',
        'The [grouping file](catalog/proposal_groups.csv) records 189 entries in 161 groups. The chart excludes 32 scope or version comparisons. Of the 17 conditional results, 13 are dependent proposals and four are deductions made in this catalogue. The [other 11 complete groups](docs/PRIORITY_79.md#scope-of-the-original-count) were outside this priority review. The dashboard below counts source entries, so its numbers use a different denominator.'
    ]


def outputs():
    check_groups()
    return {'docs/PRIORITY_79.md': register(), 'assets/priority-79.svg': priority_chart(),
            'assets/programme-scope.svg': programme_chart()}

