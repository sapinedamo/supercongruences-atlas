"""Generate the GitHub source index. Run with --check to compare without writing."""
import argparse
import priority_review as audit
import review_81 as review
import r5_release as r5
import sun_six_release as six
import sun78_release as sun78
import sun_recovery_release as recovery
import csv
import html
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREPRINT = 'https://hexagonmath.org/2612.08173v1'


def read(name):
    with (ROOT / 'catalog' / (name + '.csv')).open(encoding='utf8', newline='') as stream:
        return list(csv.DictReader(stream))


main = read('combined_progress')
extra = read('supplementary_sources')
comparisons = {v['id']:v for v in read('period_comparisons')}
additional = [v for v in comparisons.values() if v['additional_proposal']=='yes']
assert set(comparisons)<=set(v['id'] for v in main+extra) and len(comparisons)==33
assert len(additional)==15 and len({v['family'] for v in additional})==11
assert all((ROOT/v['argument']).exists() and v['scope']=='exact' and v['id'] not in review.index for v in additional)
submitted = {r['catalogue_id']: r for r in read('submitted_truncated_periods')}
checks = {r['id']: r for r in read('clause_checks')}
history = defaultdict(list)
for record in read('public_proof_history') + read('sun2019_proof_history') + read('supplementary_history'):
    history[record['id']].append(record)
for records in history.values():
    records.sort(key=lambda e: e['date'])


def safe(s):
    return (html.escape(str(s), quote=False).replace('|', '&#124;')
            .replace('[', '&#91;').replace(']', '&#93;').replace('*', '&#42;')
            .replace('_', '&#95;').replace('~', '&#126;').replace('\n', ' '))


def link(text, url):
    address = url.replace('(', '%28').replace(')', '%29').replace(' ', '%20')
    return f'[{safe(text)}]({address})'


def table(header, rows):
    def line(cells):
        return '| ' + ' | '.join(map(str, cells)) + ' |'
    return '\n'.join([line(header), line(['---'] * len(header)), *map(line, rows)])


# Each heading has a stable, ASCII-only anchor. Titles identify the exact source.
sources = {
 'Z.-W. Sun 2019': ('Sun 2019', 'Zhi-Wei Sun', 'Open Conjectures on Congruences', '[Author copy](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences)'),
 'Sun 2018 / PMD 2020': ('Sun 2018', 'Zhi-Hong Sun', 'Congruences involving binomial coefficients and Apéry-like numbers', '[Journal article, 2020](https://doi.org/10.5486/PMD.2020.8577)'),
 'Sun 2020-A': ('Sun 2020 A', 'Zhi-Hong Sun', 'New congruences involving Apéry-like numbers', ''),
 'Sun 2020-B': ('Sun 2020 B', 'Zhi-Hong Sun', 'Congruences for two types of Apéry-like sequences', ''),
 'Sun 2020-C': ('Sun 2020 C', 'Zhi-Hong Sun', 'Conjectures on congruences involving binomial coefficients and Apéry-like numbers', ''),
 'Sun 2021': ('Sun 2021', 'Zhi-Hong Sun', 'New conjectures involving binomial coefficients and Apéry-like numbers', ''),
 'Sun 2022 / AIMS': ('Sun 2022 AIMS', 'Zhi-Hong Sun', 'Supercongruences involving Apéry-like numbers and binomial coefficients', '[Journal text](https://www.aimspress.com/article/doi/10.3934/math.2022153)'),
 'Liu 2024': ('Liu 2024', 'Ji-Cai Liu', 'Supercongruences involving Apéry-like numbers and Bernoulli numbers', ''),
 'Cui–Sun 2026': ('Cui and Sun 2026', 'Cui and Sun', 'Curious identities involving Legendre polynomials and Apéry-like numbers', ''),
 'Sun 2026': ('Sun 2026', 'Zhi-Hong Sun', 'Generalizations of the Christoffel–Darboux formula and congruences involving Apéry-like numbers', ''),
 'Z.-W. Sun, Open Conjectures (2011 v59)': ('Sun 2011 v59', 'Zhi-Wei Sun', 'Open Conjectures on Congruences, v59', 'The numbering differs from the 2019 journal edition.'),
 'Z.-H. Sun, earlier collections': ('Earlier Sun papers', 'Zhi-Hong Sun', 'Some conjectures on congruences, v5', '[Super congruences for two Apéry-like sequences](https://doi.org/10.1080/10236198.2018.1515930)'),
 'Z.-H. Sun 2015': ('Domb and Almkvist Zudilin', 'Zhi-Hong Sun', 'Congruences for Domb and Almkvist–Zudilin numbers, v8', '[Journal article](https://doi.org/10.1080/10652469.2015.1034122)'),
 'Z.-W. Sun, dual sequences': ('Dual sequences', 'Zhi-Wei Sun', 'Supercongruences involving dual sequences, v5', ''),
 'H. Swisher 2015': ('Swisher 2015', 'Holly Swisher', 'On the supercongruence conjectures of van Hamme', '[Journal article](https://doi.org/10.1186/s40687-015-0037-6)'),
 'Swisher extension': ('Swisher extensions', 'Background', 'Swisher’s original cutoffs', 'The two extensions below are questions in the 302-page preprint. The source link gives the original setting.'),
 'Cui–Gu–Tang 2024': ('Cui Gu Tang 2024', 'Cui, Gu and Tang', 'Some congruences for 12-coloured generalized Frobenius partitions', ''),
 'Beckwith et al. 2022/2023': ('Beckwith and coauthors', 'Beckwith et al.', 'Theta-type congruences for colored partitions, v1', '[Journal article, 2023](https://doi.org/10.1016/j.jnt.2023.06.007)'),
 'Almkvist–Zudilin equality': ('Almkvist Zudilin equality', 'IV-C', 'Almkvist–Zudilin equality, Conjecture 1.1', ''),
}
roles = {
 'coverage-completed':'All seven across two papers', 'journal-version':'Journal version',
 'full-proof-claim':'Complete', 'partial-proof':'Partial', 'refutation-claim':'Refutation',
 'clause-refutation-claim':'Clause refuted', 'related':'Related', 'scope-candidate':'Possible match',
 'candidate-partial-proof':'Partial candidate', 'reported-proof':'Reported proof',
 'reported-announcement':'Announcement', 'withdrawn':'Withdrawn',
}
ms_roles = {
 'submitted-proof-claim':'Complete', 'submitted-combined-coverage':'Complete with checks',
 'submitted-partial-proof':'Partial', 'submitted-correction-refutation-claim':'Correction',
 'submitted-atlas-input':'Moment input', 'submitted-proposed-proof':'Proposed proof',
 'submitted-scope-match':'Scope comparison', 'submitted-version-difference':'Different version',
 'submitted-partial-open':'Partial',
}
labels = {
 'public-full-proof-claim':'Complete proposal in public work',
 'public-combined-coverage':'Complete by combining public results',
 'public-refutation-claim':'Public refutation',
 'public-clause-refutation-claim':'Public refutation of one clause',
 'exact-clause-mismatch':'Discrepancy in a printed clause',
 'atlas-proposed-proof':'Proposed proof in the Atlas',
 'public-proposed-proof':'Proposed proof in the 302-page preprint',
 'public-partial-proof':'Partial public result',
 'public-scope-related-candidate':'Related work, report or possible match',
 'public-version-difference':'Different source versions',
 'public-scope-match':'Scope comparison with the 302-page preprint',
 'no-public-or-submission-match':'No linked evidence',
}
short = {
 'SUN19-002':'Multinomial sums and p-adic integrality',
 'SUN19-003':'Prime dilations of central binomial sums and a quadratic character',
 'SUN19-004':'Binomial transforms at 8 and 16 with odd half-length cutoffs',
 'SUN19-005':'Fractional cutoffs of central binomial sums and 3-adic quotients',
 'SUN19-006':'Central binomial terms divided by k·2ᵏ and a harmonic correction',
 'SUN19-007':'Inverse cubes, central binomial sums and a harmonic correction modulo p⁴',
 'SUN19-008':'Inverse odd cubes and central binomial sums at 16',
 'SUN19-009':'Inverse squares, ternary binomials and Euler numbers',
 'SUN19-010':'Prime dilation of binomial sums with rational parameters',
 'SUN19-011':'Half-length sum of central binomial squares at 16',
 'SUN19-012':'Central and ternary binomial factors with weight 2k+1 at 27',
 'SUN19-013':'Ternary binomial sums with weight (4k+1)/(2k+1)',
 'SUN19-014':'Tail of central binomial squares at 16 and inverse binomials',
 'SUN19-015':'Reciprocal central binomial squares at 8 and harmonic sums',
 'SUN19-016':'Double binomial sum at 24',
 'SUN19-017':'Binomial coefficients C(4k,2k+1) at 48',
 'SUN19-018':'Squared binomial transform at 2',
 'SUN19-019':'Truncated binomial squares with rational parameters',
 'SUN19-023':'Weighted quartic blocks at 648, −1024 and −82944',
 'SUN19-024':'Triple binomial products at −192',
 'SUN19-026':'Triple binomial products at 8',
 'SUN19-027':'Triple binomial products at −27',
 'SUN19-028':'Triple binomial products at 64',
 'SUN19-029':'Triple binomial products at 81',
 'SUN19-030':'Fifth powers at −64 with weight 28k²+18k+3',
 'SUN19-031':'Fifth powers of central binomial coefficients at −256',
 'SUN19-032':'Seventh powers of central binomial coefficients at 256',
 'SUN19-033':'Double sums of binomial transforms',
 'SUN19-034':'Hankel determinants at −1/4 and −3/4',
 'SUN19-035':'Integer-valued weighted polynomial sums',
 'SUN19-036':'Fourth-power convolution at −1/6 and −5/6',
 'SUN19-037':'Cubic convolution with quarter parameters',
 'SUN19-038':'Catalan–Larcombe–French sums at 576',
 'SUN19-039':'Double sums at 2160 and −324',
 'SUN19-040':'Fleck–Weisman valuations',
 'AT-231':'Reciprocal powers of k+1 and 2k−1 with twisted binomial cubes at 256',
}
notes = {
 'AT-001':'The announced result predates the preprint. Counterexamples for m ≥ 2 and p > 4m leave the m = 1 case intact.',
 'AT-002':'Li and Sun cover four clauses. The later preprint adds t = −1/2 and stronger precision.',
 'AT-003':'Li and Sun cover three clauses. The later preprint adds both t = ±1/2 cases.',
 'AT-009':'Liu and Mao give n = 1, 2, 3. The later preprint covers all n, taking the omitted modulus to be p⁴.',
 'AT-010':'All n for p ≥ 5, interpreting the omitted modulus in (6.2) as p⁴.',
 'AT-040':'Guo gives p³ and Mao gives p⁴ for the first sum. Theorem 27.1 gives the second. The other seven sums require separate matches.',
 'AT-070':'The split sign in this version fails. Theorem 16.3 gives the correction.',
 'AT-082':'The displayed comparison differs from AIMS 3.4. Only the matching terms transfer.',
 'AT-126':'The split formula differs from AIMS 6.10. The journal version has a proposed proof.',
 'AT-129':'The second split branch differs from AIMS 6.13. The journal version has a proposed proof.',
 'AT-139':'The preprint gives a counterexample and the corrected pair in Corollary 4.6.',
 'AT-164':'One split clause has a corrected denominator. Other clauses require separate checks.',
 'AT-258':'Complete by combination for the stated split primes. Restore the omitted final term before applying the character.',
 'SUN19-010':'Mortenson handles first-level parameters. Higher dilations and exact precision require separate arguments.',
 'SUN19-020':'The last equality of (ii) fails at 11. The earlier CM evaluations concern specific bases.',
 'SUN19-021':'Theorem F covers (i) and (ii). The two-thirds cutoff in (iii) is separate.',
 'SUN19-022':'Partial. Most early results are at n = 1. The four-equation candidate does not settle all twelve displays.',
 'SUN19-023':'The 648 block is covered for all n. The other two all-index formulas require separate proofs.',
 'SUN19-024':'The public inert case and the preprint’s split value cover (i). The weighted sum and denominator remain separate.',
 'SUN19-025':'Only (iv) matches A26 after changing the overall sign. Parts (i)–(iii) have other parameters.',
 'SUN19-026':'Part (i) uses Theorem 14.3 and checks at 3, 13, 47. The weighted (2.27) is separate.',
 'SUN19-027':'Part (i) uses Theorem 14.4 and a check at 13. The multiplier (2.28) is separate.',
 'SUN19-029':'Complete by combination. Sun and Sun–Ye cover (i). Theorem E covers (ii).',
 'SUN19-055':'Complete by combination. Wang–Sun give (i). Beukers and Sun–Ye give both comparisons of (ii).',
 'SUN19-066':'The first two contributions are special cases. Theorem 1, equation (4), covers all multipliers.',
 'EARLY-04':'The displayed split formula fails at 19. See the same expression in Sun 2019, 99(i).',
}


def primary_url(r):
    url = r['original_url']
    if url.endswith('1803.10051'):
        return url + 'v7'
    return url


def by_number(r):
    return [int(num) for num in re.findall(r'\d+', r['original_number'])]


def row_link(i):
    if i.startswith('AT-'):
        return 'docs/PRIORITY.md#' + i.lower()
    if i.startswith('SUN19-'):
        return 'docs/SUN2019.md#' + i.lower()
    if i.startswith('EXT-'):
        return 'docs/TRUNCATED_PERIODS.md#' + i.lower()
    return 'docs/EXTENDED_CATALOG.md'


def reference(e):
    authors = e['authors'].replace('; ', ', ')
    role = roles[e['role']]
    if e.get('kind') == 'original remark attribution':
        role = 'Partial, cited by Sun' if e['role'] == 'partial-proof' else 'Reported by Sun'
    if e['id'] in ('AT-006', 'AT-011') and 'Pineda' in authors:
        role = 'Complete, later proof and extensions'
    if e['id'] == 'AT-011' and e['role'] == 'reported-announcement':
        role = 'Proof outline'
    if e['id'] in ('AT-006', 'AT-011') and e['role'] == 'full-proof-claim' and 'Omega' in authors:
        role = 'Complete, Lean source'
    if e['id'] == 'AT-063' and '356474580' in e['url']:
        role = 'First two formulas'
    text = link(authors + ' (' + e['date'] + ')', e['url']) + ' · ' + role
    if e['id'] in ('AT-050','AT-051','AT-063','AT-064','AT-072','AT-073','AT-079','AT-212') and e['kind'] == 'author copy':
        text += ' · ' + e['version'].replace('Author copy uploaded ', 'Text ')
    if '359579007' in e['url']:
        text += ' · Text by Dec 2023 · ' + link('Journal', 'https://doi.org/10.1007/s11464-024-0146-x')
    if e['id'] == 'SUN19-010' and e['authors'] == 'Eric Mortenson':
        text += ' · ' + link('Companion paper', 'https://doi.org/10.1016/S0022-314X(02)00052-5')
    if e['id'] == 'SUN19-022':
        parts = re.findall(r'\(2\.\d+\)', e['scope'])
        if parts:
            text += ' ' + ', '.join(dict.fromkeys(parts))
        elif 'n=1' in e['scope']:
            text += ' at n = 1'
    return text


def citations(i):
    refs = [reference(e) for e in history[i] if e['url'] != PREPRINT and e['role'] != 'original-conjecture']
    if i in submitted:
        ms = submitted[i]
        role = ms_roles[ms['submitted_result_type']]
        if i in ('AT-044', 'AT-063', 'AT-079', 'AT-121', 'AT-212', 'AT-277'):
            role = 'Complete, later derivation'
        if i == 'EXT-R26-20':
            role = 'Extension'
        href = 'docs/TRUNCATED_PERIODS.md#' + i.lower()
        if ms['submitted_result_type'] == 'submitted-atlas-input':
            refs.append(link('Proposed proof in the Atlas', 'docs/RECIPROCAL_SUMS.md') + ' · ' +
                        link('MS input', PREPRINT) + ' · ' + link('Scope', href))
        else:
            refs.append(link('Pineda Montoya & Menđušić (2026-12-26)', PREPRINT) + ' · ' + role + ' · ' + link('Scope', href))
    if not refs:
        return 'No proposal located'
    if not (i in submitted or any(e['role'] not in ('related','scope-candidate') for e in history[i])):
        refs.insert(0, 'No confirmed proposal')
    return '<br>'.join(refs)


def comment(row):
    i = row['id']
    ms = submitted.get(i)
    events = [e for e in history[i] if e['url'] != PREPRINT]
    st = row.get('combined_evidence_status')
    if i in audit.by_id:
        note = audit.by_id[i]['note']
    elif i in notes:
        note = notes[i]
    elif ms and ms['submitted_result_type'] == 'submitted-proposed-proof':
        note = ms['manuscript_locator'] + '. ' + ms['claimed_scope']
        if i in {'EXT-R26-12','EXT-R26-13','EXT-R26-14','EXT-R26-15'}:
            theorem = 7 + int(i[-2:])
            note = f'Sun and Ye, Theorem 1.{theorem}, cover the unweighted split case. ' + note
    elif i in checks:
        note = checks[i]['scope']
    elif st == 'atlas-proposed-proof':
        note = ms['claimed_scope']
    elif st == 'public-refutation-claim':
        note = next(e['scope'] for e in events if e['role'] == 'refutation-claim')
    elif st == 'public-full-proof-claim':
        note = next(e['scope'] for e in history[i] if e['role'] == 'full-proof-claim')
    elif ms and ms['submitted_result_type'] == 'submitted-proof-claim':
        loc = ms['manuscript_locator']
        scope = ms['claimed_scope']
        if i.startswith('AT-') and 273 <= int(i[-3:]) <= 294:
            note = loc + ' covers this journal statement on its original domain.'
        elif i in {'AT-023','AT-024','AT-025','AT-027','AT-035','AT-036','AT-037'}:
            note = loc + ' gives the preprint evaluation for this source number.'
        elif scope.startswith('Manuscript states same formulas'):
            note = 'Proof via the journal formulas and the preprint comparison.'
            if i == 'AT-119':
                note += ' The source has a restricted prime domain.'
            if i == 'AT-142':
                note += ' The original inert claim asks only for precision p.'
        else:
            note = (loc + '. ' if loc.startswith(('§','Theorem','Proposition','Coroll','(')) and loc.split(',')[0] not in scope else '') + scope
    elif ms and (not events or ms['submitted_result_type'] == 'submitted-correction-refutation-claim'):
        loc = ms['manuscript_locator']
        if ms['submitted_result_type'] == 'submitted-scope-match':
            note = loc + '. ' + ('A comparison of inert weights only.' if 'Only the last' in ms['claimed_scope']
                                 else 'Moment coverage documented. Full coverage of all clauses remains unconfirmed.')
        else:
            note = (loc + '. ' if loc.startswith(('§','Theorem','Proposition','Coroll')) else '') + ms['claimed_scope']
    elif i.startswith('SUN19-') and row['statement_comparison']:
        note = row['statement_comparison']
    elif events:
        proof = next((e for e in reversed(events) if e['role'] == 'partial-proof'), events[-1])
        note = proof['scope']
        if i.startswith('EARLY-') or i.startswith('DUAL-'):
            note = ' '.join(e['scope'] for e in events)
    else:
        note = row.get('statement_comparison') or 'No matching proof recorded for this source number.'
    note = re.sub(r';\s+([a-z])', lambda m: '. ' + m[1].upper(), note).replace('; ', '. ')
    result = safe(note)
    if i in checks or i == 'EARLY-04':
        w = checks.get(i, checks['SUN19-099'])
        at = 'docs/CHECKS.md#' + w['id'].lower()
        label = 'Domain issue' if w['scope'].startswith('Domain issue') else 'Clause discrepancy'
        result = link(label + ' · ' + w['parameters'], at) + ' · ' + result
    if st == 'public-combined-coverage' and i not in audit.by_id:
        result += ' ' + link('Derivation', 'docs/AUDIT.md')
    if i in audit.by_id:
        review = audit.by_id[i]
        k = review['group_id']
        result = link('Priority · ' + audit.short[audit.verdict(review)], 'docs/PRIORITY_90.md#' + k.lower()) + '<br>' + safe(review['note'])
        if k == 'SUN19-076':
            result += ' ' + link('Derivation', 'docs/DOMB_76.md') + ' · ' + link('Checks', 'tools/verify_sun2019.py')
    return result


proof_review={v:record for record in read('comparison_28') for v in record['records'].split(' / ')}
assert len(proof_review)==34 and len({r['family'] for r in proof_review.values()})==28

def entry(row):
    i = row['id']
    label = row['original_number']
    if i.startswith('SUN19-'):
        label = 'No. ' + label
    if row.get('entry_type') == 'Extension':
        label += ' (background)'
    if i == 'AT-004':
        label = 'Remark 4.3'
    head = '**' + link(label, primary_url(row)) + '** · ' + link(i, row_link(i))
    title = short.get(i, row['topic']).rstrip('.')
    if i in ('AT-271','AT-307'):
        title = 'Square congruence at x(1−x) under the inert-prime hypothesis, with one rational constant modulo p³'
    original = [link(e['authors'] + ' (2008), eq. (21)', e['url'])
                for e in history[i] if e['role'] == 'original-conjecture']
    refs = citations(i)
    details = comment(row)
    if i in review.index:
        result = review.index[i]
        label = review.LABELS[result['status']]
        if result['cohort'] == 'additional':
            label += ' (additional)'
        new = link(label, result['argument'])
        if i == 'SUN19-081':
            new=link('Trure Turing · earlier work on (i)','https://www.trureturing.org/research/sun-a006077-hankel-determinants/')+'<br>'+new
        if i == 'SUN19-031':
            new = link('Guillera & Zudilin, then G.-S. Mao (2019)', result['reference']) + '<br>' + new
        if i == 'SUN19-049':
            new = link('MS Theorem 6.1 (2026)', result['reference']) + '<br>' + new
        if i == 'DUAL-13':
            new = link('Long, Osburn & Swisher (2014)', 'https://arxiv.org/abs/1404.4723') + '<br>' + link('C. Wang & S.-J. Wang (2025)', result['reference']) + '<br>' + new
        refs = new if refs == 'No proposal located' else refs+'<br>'+new
        details = safe(result['summary'])
    if i in comparisons:
        finding = comparisons[i]
        if finding['additional_proposal']=='yes' or finding['scope']=='refuted':
            refs = refs.replace('No confirmed proposal<br>', '').replace('No proposal located','')
        if finding['additional_proposal']=='yes':
            flag = 'Proposed proof'
        else:
            flag = {'exact':'Prior coverage','refuted':'Correction and scope',
                    'partial':'Clause comparison','related':'Related result'}[finding['scope']]
        if i not in review.index and finding['scope']!='related':
            details = safe(finding['summary'])
        if i=='AT-028':
            details += ' ' + safe(finding['summary'])
        if i!='SUN19-054':
            refs = '<br>'.join(x for x in (refs,link(flag, finding['argument'])) if x)
    if i=='SUN19-015':
        refs = link('Z.-H. Sun (2022), (iv)', 'https://arxiv.org/pdf/2210.17255v4#page=28') + '<br>' + link('Y. Liu, stronger (iv)', 'https://borowiecki.dev/pdf/2610.34160#page=8') + '<br>' + refs
    if i=='SUN19-054':
        refs = link('Tauraso (2017), (23) and (26)','https://arxiv.org/abs/1701.00729') + '<br>' + link('G.-S. Mao and R. Tauraso, part of (i)','https://doi.org/10.1016/j.jmaa.2024.128651') + '<br>' + link('Proposed proof of (i)–(ii)','docs/HARMONIC_54.md') + '<br>' + refs
    if i=='DUAL-13':
        title = 'Eight square-sum congruences for Catalan transforms at −16, −27, −64 and −432'
        refs += '<br>' + link('Parameter extension','docs/CATALAN_82.md')
    if i in proof_review:
        review_item=proof_review[i]
        refs+='<br>'+link('Complete proof candidate · '+review_item['paper'],'docs/COMPARISON_REVIEW.md')
    if i in {'AT-256','AT-257'}:
        refs+='<br>'+link('Complete proof candidate · X, D','docs/VI_XD_review.md')
        details+=' The proposed proof includes the exceptional primes of the journal version.'
    if i=='AT-255':
        refs+='<br>'+link('Earlier split candidate and inert tests','docs/CM19.md')
        details=safe(r5.by_id[i][0]['scope'])
    if i=='SUN19-082':
        refs='<br>'.join([link('Earlier Lean reports · '+k,'https://lefttosolve.com/p/oeis-'+k.lower()) for k in ('A278415','A275027','A278405')]+[refs])
    for rr in r5.by_id[i]:
        if refs in ('No proposal located','No confirmed proposal'): refs=''
        flag=r5.coverage_labels[rr['coverage']]
        name='S. Pineda Montoya & V. Menđušić · R5 '+rr['paper']+' · '+flag
        if rr['deposit_status']!='Published': name+=' (reserved; under review)'
        else: name+=' (published '+r5.public_dates[rr['identifier']]+' UTC)'
        refs='<br>'.join(x for x in (refs,link(name,rr['url'])) if x)
        details += ' '+safe(rr['locator']+'. '+rr['scope']+' Prior credit: '+rr['priority_note'])
    if i in six.by_id:
        rr=six.by_id[i]
        if refs in ('No proposal located','No confirmed proposal'): refs=''
        paper=six.paper_map[rr['paper']]
        title_ref=link('Complete proof candidate · '+rr['paper']+' · '+rr['identifier']+'v1 ('+rr['deposit_status'].lower()+')',six.hexagon(paper))
        pdf=link('PDF',paper['pdf']) if paper.get('pdf') else ''
        refs='<br>'.join(x for x in (refs,title_ref,pdf,link('Scope and credit',six.DOC)) if x)
        details='Earlier R5 scope: '+details+' Latest proof candidate: '+safe(rr['locator']+'. '+rr['scope']+' Prior credit: '+rr['priority_note'])
    if i == sun78.ID:
        refs='<br>'.join(x for x in (refs,link('R16 full-scope proof candidate · '+sun78.IDENTIFIER+'v1 (published)',sun78.URL),link('Scope and credit',sun78.DOC)) if x)
        details='Earlier scope: '+details+' R16 presents a proposed argument for all three assertions, including the small primes and a second normalized digit. Independent mathematical review remains pending.'
    if i in recovery.by_id:
        rr=recovery.by_id[i]
        paper=recovery.paper_map[rr['paper']]
        if refs in ('No proposal located','No confirmed proposal'): refs=''
        refs='<br>'.join(x for x in (refs,link(recovery.labels[rr['coverage']]+' · '+rr['identifier']+' (submitted)',rr['hexagon_url']),link('PDF',paper['pdf']),link('Scope and credit',recovery.DOC)) if x)
        details='Earlier scope: '+details+' Recovery series: '+safe(rr['locator']+'. '+rr['scope']+' Prior credit: '+rr['priority_note'])
    return ['<br>'.join([head, safe(title), *original]), refs, details]


def group_link(source):
    title = sources[source][0]
    return link(title, '#' + title.lower().replace(' ', '-'))


def make_index():
    all_rows = main + extra
    ids = {row['id'] for row in all_rows}
    assert len(ids) == len(all_rows) and set(history) <= ids and set(submitted) <= ids
    groups = defaultdict(list)
    for row in all_rows:
        groups[row['original_source']].append(row)
    assert set(sources) == set(groups)
    primary = set(r['original_source'] for r in main)
    in_main = [r['id'] for r in main]
    a = sum(bool(history[i]) for i in in_main)
    b = sum(i in submitted for i in in_main)
    both = sum(any(e['url'] != PREPRINT for e in history[i]) and i in submitted for i in in_main)
    review_section = review.opening(table)
    review_section.insert(1, '**R5 snapshot.** The latest balance is 52 proposed proofs and 3 partial results. See the [28 December current register](catalog/review_81_dec28.csv).')
    sections = ['# Supercongruences Atlas',
        '**28 December 2026** · ' + str(len(main)) + ' main entries · ' + str(len(extra)) + ' supplementary records',
        '[Recovered Sun submissions and current balance](#recovered-sun-manuscripts-and-current-catalogue-balance) · [Earlier six Sun preprints](#six-new-sun-preprints) · [Current 18-entry balance](#sun-78-and-the-current-18-entry-project-28-december-2026) · [27 December snapshot](#the-18-entry-project-27-december-snapshot) · [Pre-recovery catalogue balance](#catalogue-balance-28-december-2026) · [R5 preprints](#r5-supercongruence-series) · [Earlier R5 follow-up](#follow-up-on-partial-entries) · [Latest comparisons](#factorial-blocks-and-truncated-periods) · [81-entry review](#review-of-81-entries) · [Programme](#programme-scope) · [Priority](#priority-review) · [17 proposals](docs/PROPOSED_PROOFS.md) · [Last 11](#the-last-11-groups) · [Source index](#source-index) · [Sun 2019](#sun-2019) · [Progress](#progress) · [Supplement](#supplementary-records) · [Data](catalog/combined_progress.csv)',
        *recovery.opening(table),
        *[line.replace('**Sun 2019.** All 35', '**Sun 2019 (pre-recovery snapshot).** All 35').replace('## Catalogue balance (28 December 2026)', '## Catalogue balance (28 December 2026)') for line in sun78.opening(table)],
        *sun78.historical_opening(table, link),
        *r5.opening(table, link),
        '''## R10 companion series (submitted)

Five joint Apéry-like and Almkvist–Zudilin manuscripts (293 prepared PDF pages) have been submitted to HexagonMath. [Assigned identifiers, relationship to AT-009/AT-010 and EXT-R26-24, and reproducibility](docs/R10_APERY_LIKE.md) · [R10 supplement DOI](https://doi.org/10.5281/zenodo.25673406) · [Release verifier](tools/check_r10_release.py). The series extends existing atlas entries; public-preprint and conjecture counts are unchanged pending publication and a separate statement-level audit.''',
        '''## Review of 28 proof candidates

**28 families across 34 source entries have complete proof candidates in the indicated editions.** The 20 comparison cases and eight additional cases are already in the two registers below. Repeated editions count once. This is a review of proposed arguments, with no claim of priority or independent certification.

| Group | Families | Statements | Verification |
| --- | ---: | --- | --- |
| IV | 4 | PMD 4.8 and AIMS 5.20–5.22 | [Marked periods and the septic unit](docs/IV_V_review.md) |
| V | 13 | Z.-W. Sun 2019, 85–97 | [Conjugate endpoints and signs](docs/IV_V_review.md) |
| VI | 2 | Z.-W. Sun 2019, 25 and 27 | [All multipliers and branch primes](docs/VI_XD_review.md) |
| X, D | 1 | Z.-H. Sun 2020-C, 2.35 | [Sextic comparison at −43](docs/VI_XD_review.md) |
| IX | 4 | AIMS 5.28, 5.30 and 2021, 2.30–2.31 | [Cartier traces and modular derivatives](docs/IX_X_review.md) |
| X, B–C | 4 | AIMS 5.6, 5.23, 5.24, 5.31 | [Reciprocal moments](docs/IX_X_review.md) |

[All 28 families and original links](docs/COMPARISON_REVIEW.md) · [CSV](catalog/comparison_28.csv) · [Exact checks and CUDA replay](tools/period_jets/README.md)

**Outside the 28.** AIMS 5.34 now has a [complete proof candidate in R5 X](https://hexagonmath.org/2612.09029v1), published on 27 December 2026 UTC. The [earlier split result and 2,569 inert tests](docs/CM19.md) remain historical evidence; the proposed inert tensor comparison requires independent verification.''',
        '## Factorial blocks and truncated periods',
        '**15 further records in 11 families have proposed proofs outside the review of 81.** The [crosswalk](catalog/period_comparisons.csv) includes previously covered statements, corrections and related results. Only the rows marked yes in its additional proposal column enter this count.',
        table(['Argument','Additional records','Families','Catalogue IDs'],[
            [link('Factorial blocks and companion papers','docs/HEXAGON_00907.md'),10,7,'AT-019, 094, 108, 110, 227, 241–245'],
            [link('Cubic periods and harmonic weights','docs/HARMONIC_54.md'),2,2,'AT-020, 021'],
            [link('Quartic moments at 2304','docs/QUARTIC_82.md'),3,2,'AT-173, 251, 297']]),
        'The [109-page preprint](https://hexagonmath.org/pdf/2612.00907v1) proves polynomial moment statements. The reciprocal-weight conclusions also use earlier results and the derivations linked above. The 2020 versions AT-109, 111 and 112 have false clauses. Their journal counterparts are counted separately. Independent review of the transfer and comparison inputs is pending.',
        '[Sun 15](docs/MORE_SUN.md) · [Sun 17](docs/BASE48.md) · [Sun 21](docs/MORE_TOWERS.md) · [Sun 27](docs/SUN27_82.md) · [Sun 54(i)–(ii)](docs/HARMONIC_54.md) · [Sun 54(iii)](docs/HEXAGON_00907.md#a-universal-correction-of-sun19-054iii) · [Catalan transforms](docs/CATALAN_82.md) · [Five-base CUDA run](docs/PERIODS_82.md)',
        *review_section, '## Programme scope', '**Historical baseline before the 81-entry review**', *audit.programme_section()[1:], *audit.priority_section(), '## Source index']
    index = []
    for source in sources:
        if source not in primary:
            continue
        g = groups[source]
        index.append([group_link(source), len(g), sum(r['baseline_209']=='yes' for r in g),
                      sum(r['combined_evidence_status']=='no-public-or-submission-match' for r in g),
                      sum(r['id'] in submitted for r in g)])
    sections += ['The original number opens the paper. The catalogue ID opens the notes. Each author link leads to the proposed solution or its documented source. **MS** denotes [HexagonMath 2612.08173v1](https://hexagonmath.org/2612.08173v1).', table(['Jump to collection','Entries','Previously unmatched','Unlinked at baseline','With MS comparison'], index),
        '## How to read the proposals',
        'The **Proposed solution** column records claims and contributions at their documented scope. **Proposed proof** links to the preprint or Atlas derivation. Its scope notes list the inputs used. **Complete** refers to the entire source entry at its stated precision. **Partial** covers specific clauses, primes, weights or lower precision. A refutation or a correction is marked separately. Related work, scope comparisons and announcements carry no claim of a complete proof.',
        'Contributions follow the earliest public dates located for each scope. A first deposit can precede the version checked. Equal or incomplete dates leave the relative order unresolved. A link to a remark gives the attribution there when a primary text could not be located. An empty search result does not establish that the problem is open.',
        '**MS** refers to S. Pineda Montoya and V. Menđušić, [*Supercongruences for Apéry-like sequences and truncated periods*](https://hexagonmath.org/2612.08173v1), HexagonMath 2612.08173v1, 26 December 2026, 302 pages. [PDF](https://hexagonmath.org/pdf/2612.08173v1) · [Theorem concordance](docs/TRUNCATED_PERIODS.md) · [Code and reproducibility](https://doi.org/10.5281/zenodo.25647404). The code DOI is separate from the preprint.',
        '[Methods and combined proofs](docs/AUDIT.md) · [Exact calculations](docs/CHECKS.md) · [History for Sun 2019](catalog/sun2019_proof_history.csv) · [Other public contributions](catalog/public_proof_history.csv) · [Preprints and code](papers/README.md)']
    for collection in [True,False]:
        if not collection:
            sections.extend(['## Supplementary records',
                'These records include earlier editions, individual clauses, a remark and two extensions. They are outside the main count. Statements can overlap across editions.',
                ' · '.join(group_link(s) for s in sources if s not in primary),
                '[Source list](catalog/supplementary_sources.csv) · [Public contributions](catalog/supplementary_history.csv) · [Extended catalogue](docs/EXTENDED_CATALOG.md)'])
        for source,(title,author,paper,details) in sources.items():
            if (source in primary) != collection:
                continue
            items = sorted(groups[source], key=by_number)
            header = author + ' · ' + link(paper, primary_url(items[0]))
            if details:
                header += ' · ' + details
            parts = [items]
            if source == 'Z.-W. Sun 2019':
                parts = [items[j:j+25] for j in range(0,len(items),25)]
                header += '\n\n' + ' · '.join(link(f'{j+1}–{j+25}', f'#sun-2019-{j+1}-to-{j+25}') for j in range(0,len(items),25))
            sections.extend(['## '+title,header])
            for j,part in enumerate(parts):
                if len(parts)>1:
                    sections.append(f'### Sun 2019 {j*25+1} to {j*25+25}')
                sections.append(table(['Conjecture and original paper','Proposed solution','Scope and comments'], [entry(row) for row in part]))
                sections.append('[Back to the source index](#source-index) · [Supplementary records](#supplementary-records)')
    original = [r for r in main if r['baseline_209']=='yes']
    sun = [r for r in main if r['id'].startswith('SUN19-')]
    counts = [Counter(r['combined_evidence_status'] for r in g) for g in (main,sun,original)]
    assert set(counts[0]) <= set(labels)
    missing = counts[0]['no-public-or-submission-match']
    cols = [[name,*[cnt[k] for cnt in counts]] for k,name in labels.items()]
    cols.append(['**Total**',len(main),len(sun),len(original)])
    nms = sum(i in submitted and submitted[i]['submitted_result_type'] in ('submitted-proof-claim','submitted-proposed-proof') for i in in_main)
    sections.extend(['## Progress',
        '**Pre-review counts.** For current decisions see the [27 December evidence ledger](#current-catalogue-status-27-december-2026) and the [current 81-entry CSV](catalog/review_81_dec27.csv).',
        f'**{len(original)-counts[2]["no-public-or-submission-match"]} of the {len(original)} previously unmatched entries have evidence.** Of the {missing} entries then unmatched, {counts[1]["no-public-or-submission-match"]} are in the 2019 journal collection. An entry can contain several separate clauses. The columns overlap and should be read independently. The seven supplementary proposals in the [scope review](docs/PROPOSED_PROOFS.md) fall outside this table.',
        table(['Evidence before the latest review','Main entries','Sun 2019','Previously unmatched'],cols),
        f'The main catalogue has public records for {a} entries. The 302-page preprint is compared with {b} of them, including {both} with another public reference. Of the {len(main)-a} entries without a linked paper, {len(main)-a-missing} have an exact arithmetic check only. In the main catalogue, {nms} entries have direct proof proposals in the preprint, including overlapping editions and prior results. The dashboard counts each source entry once.',
        'The [2019 paper matrix](catalog/sun2019_papers.csv) compares the 100 numbers with 24 manuscripts. The [230-entry review](catalog/review_230.csv) includes all [209 previously unmatched entries](catalog/pending_209.csv), of which 79 are in the 2019 edition.',
        '[Baseline unlinked entries](catalog/unlinked.csv) · [Original editions](catalog/public_sources.csv) · [2019 data](catalog/sun2019_progress.csv) · [Other 311 entries](catalog/public_progress.csv) · [Preprint concordance](catalog/submitted_truncated_periods.csv) · [Proposed proofs for reciprocal sums](docs/RECIPROCAL_SUMS.md)',
        '[Selected public literature](docs/PUBLIC_PROOFS.md) · [27 exact witnesses](catalog/clause_checks.csv) · [Verification scripts](tools/) · [Back to the source index](#source-index)',
        'To regenerate the tables, the priority register and both charts from the catalogue, run ~python3 tools/render_readme.py~. Use ~--check~ to detect stale generated files. Run ~python3 tools/audit_catalog.py~ to verify the underlying register.'.replace('~',chr(96))])
    return '\n\n'.join(sections)+'\n'


def refresh_source_counts(document):
    start, end = '<!-- source-counts -->', '<!-- /source-counts -->'
    if document.count(start) != 1 or document.count(end) != 1:
        raise ValueError('Expected one marked source-count table in README.md')
    before, marked = document.split(start)
    _, after = marked.split(end)
    counts = Counter(row['original_source'] for row in main)
    entries = ['| Collection | Entries |', '| --- | ---: |']
    for source, (title, *_rest) in sources.items():
        if source in counts:
            anchor = title.lower().replace(' ', '-')
            entries.append(f'| [{title}](#{anchor}) | {counts[source]} |')
    entries.append(f'| [Supplementary records](#supplementary-records) | {len(extra)} |')
    return before + start + '\n' + '\n'.join(entries) + '\n' + end + after


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    args = parser.parse_args()
    generated = audit.outputs()
    index_path = ROOT / 'README.md'
    document = index_path.read_text(encoding='utf8') if index_path.exists() else ''
    if '<!-- source-counts -->' in document or '<!-- /source-counts -->' in document:
        generated['README.md'] = refresh_source_counts(document)
    else:
        generated['README.md'] = make_index()
    old_review = review.document(table, link)
    first, rest = old_review.split('\n\n', 1)
    generated['docs/REVIEW_81.md'] = first+'\n\n'+sun78.review_notice()+six.review_notice().replace('../catalog/project_18.csv','../catalog/project_18_dec27.csv')+rest
    generated.update(six.outputs(table))
    generated.update(sun78.outputs(table))
    generated.update(recovery.outputs(table))
    for path, result in generated.items():
        target = ROOT / path
        if args.check:
            if not target.exists() or target.read_text(encoding='utf8') != result:
                raise SystemExit(f'{path} differs from the generated catalogue.')
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(result, encoding='utf8')
    print(f'{len(main)} primary rows, {len(extra)} supplementary records, {len(audit.rows)} priority groups and two charts.')
