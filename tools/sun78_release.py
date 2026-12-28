"""28 December 2026 Sun 78 update: published preprint and supplement.

Keep the 27 December two-series ledgers intact. Derive the new snapshots
from that baseline without changing original IDs, attributions or scopes
of any other entries.
"""
from collections import Counter
import sun_six_release as six

ID = 'SUN19-078'
DOI = 'https://doi.org/10.5281/zenodo.25719697'
TITLE = "On weighted Domb sums and Sun's Conjecture 78"
DOC = 'docs/SUN78_R16.md'
STATUS = 'Published'
IDENTIFIER = '2612.10443'
URL = 'https://hexagonmath.org/' + IDENTIFIER + 'v1'
LOCATOR = 'R16, Main Theorem; Sections 15–18'
SCOPE = ('Proposed full-scope argument for the normalized weighted Domb dilation, '
         'the prime-length congruence modulo p^5, and positive integrality. '
         'Includes the small primes 3 and 5 and a second normalized digit. '
         'Independent mathematical review remains pending.')
CREDIT = ('Retains the original conjecture of Z.-W. Sun (2019) and the earlier '
          'partial positivity and 2-integrality evidence. No priority claim.')
INTRO = [
    '## Sun 78 and the current 18-entry project (28 December 2026)',
    '**15 complete proof candidates and 3 partial results.** R16 adds a full-scope '
    'proposed argument for Sun 78. The six earlier manuscripts cover eight entries '
    'and the next six cover another six. The 46-page article brings the total to '
    '13 public preprints (295 prepared pages). The 105-page extended '
    'version is a supplement. All complete candidates '
    'remain subject to independent mathematical review.',
    '**Sun 78 — ' + TITLE + '.** Santiago Pineda Montoya (Colombia) and Vedran Menđušić '
    '(Croatia). [Scope and deposit status](' + DOC + '). Zenodo published the '
    '[supplement and reproducibility code](' + DOI + ') (DOI 10.5281/zenodo.25719697) on 28 December 2026. '
    'HexagonMath published [' + IDENTIFIER + 'v1](' + URL + ') on the same date.',
    '**Sun 2019.** All 35 full-scope candidates in the 100-entry collection now have public preprints. '
    'The six papers on Sun 23, 30, 32, 49, 67 and 74 and the [Hankel paper on Sun 80 and 81](https://hexagonmath.org/2612.09034v1) '
    'cover eight entries in seven articles. The 18-entry project includes both dual-sequence problems and excludes Sun 80 and 81.',
    '[Current 18-entry register](catalog/project_18.csv) · '
    '[28 December evidence ledger](catalog/effective_status_dec28.csv) · '
    '[81-entry review](catalog/review_81_dec28.csv) · '
    '[30-entry follow-up](catalog/partial_review_dec28.csv).',
    'The three remaining partial entries are Almkvist–Zudilin IV-C / 1.1, '
    'SW-unit (Swisher extension), and Beckwith et al. 1.6. '
    'The 27 December snapshot below records the state before R16.'
]


def update(rows, updates):
    result = []
    hits = 0
    for row in rows:
        row = dict(row)
        if row['id'] == ID:
            hits += 1
            assert set(updates) <= set(row)
            row.update(updates)
        result.append(row)
    assert hits == 1
    return result


def project():
    return update(six.project(), dict(
        coverage='complete-candidate', paper='R16 Sun 78',
        deposit_status=STATUS, locator=LOCATOR, hexagon_url=URL, pdf='',
        code_doi=DOI, remaining='Independent mathematical review pending'))


def effective():
    return update(six.effective(), dict(
        status='complete-candidate',
        basis='28 December 2026 R16 complete proof candidate. HexagonMath preprint and Zenodo supplement published. Independent mathematical review pending.',
        six_paper='R16 Sun 78', six_identifier=IDENTIFIER, six_deposit_status=STATUS, six_code_doi=DOI))


def review_rows():
    return update(six.review_rows(), dict(status='proposed-proof', summary=SCOPE, argument=DOC, six_identifier=IDENTIFIER))


def follow_rows():
    return update(six.follow_rows(), dict(status='proposed-proof', paper='R16 Sun 78, '+LOCATOR,
                                        scope=SCOPE, dependencies=CREDIT, argument=DOC, six_identifier=IDENTIFIER))


def opening(table):
    pending = [[label, gap] for key, (label, gap) in six.PENDING.items() if key != ID]
    return [*INTRO,
            table(['Remaining partial entry','Remaining problem'], pending),
            '## Catalogue balance (28 December 2026)',
            six.counts_table(table, effective())]


def historical_opening(table, link):
    return [s.replace('catalog/project_18.csv','catalog/project_18_dec27.csv')
             .replace('[All 18 entries]','[All 18 entries on 27 December]')
             .replace('[Current evidence ledger (453 IDs)]', '[27 December evidence ledger (453 IDs)]')
             .replace('[Current 81-entry review]', '[27 December 81-entry review]')
             .replace('[Current 30-entry follow-up]', '[27 December 30-entry follow-up]')
             .replace('## The 18-entry project','## The 18-entry project (27 December snapshot)')
             .replace('## Four open entries','## Four partial entries (27 December snapshot)')
             for s in six.opening(table, link)]


def validate():
    p, e, r, f = project(), effective(), review_rows(), follow_rows()
    assert len(p) == 18 and Counter(x['coverage'] for x in p) == {'complete-candidate':15,'partial':3}
    published = [x for x in p if x['coverage'] == 'complete-candidate']
    assert all(x['deposit_status'] == STATUS and x['hexagon_url'] and x['code_doi'] for x in published)
    assert len({x['hexagon_url'] for x in published}) == 13
    assert next(x for x in published if x['id'] == ID)['hexagon_url'] == URL
    import r5_release
    sun = [x for x in e if x['id'].startswith('SUN19-') and x['status'] == 'complete-candidate']
    assert len(sun) == 35 and all(
        (x['six_deposit_status'] == STATUS and x['six_identifier']) or
        any(link['coverage'] == 'complete-candidate' and link['deposit_status'] == STATUS
            for link in r5_release.by_id[x['id']]) for x in sun)
    assert len(e) == 453 and len({x['id'] for x in e}) == 453
    assert Counter(x['status'] for x in e)['complete-candidate'] == 91
    assert Counter(x['status'] for x in e)['partial'] == 95
    r = [x for x in r if x['cohort'] != 'additional']
    assert len(r) == 81 and Counter(x['status'] for x in r) == {'proposed-proof':52,'partial':3,'unresolved':13,'refuted':11,'prior-full':1,'scope':1}
    assert len(f) == 30 and Counter(x['status'] for x in f) == {'proposed-proof':27,'partial':3}
    for before, after in [(six.project(),p),(six.effective(),e),(six.review_rows(),review_rows()),(six.follow_rows(),f)]:
        assert len(before)==len(after)
        assert [a['id'] for a in before if a!=next(b for b in after if b['id']==a['id'])]==[ID]


def outputs(table):
    validate()
    return {
        'catalog/project_18_dec27.csv':six.csv_text(six.project(dec27=True)),
        'catalog/project_18.csv':six.csv_text(project()),
        'catalog/effective_status_dec28.csv':six.csv_text(effective()),
        'catalog/review_81_dec28.csv':six.csv_text(review_rows()),
        'catalog/partial_review_dec28.csv':six.csv_text(follow_rows())
    }


def review_notice():
    return "> **28 December 2026 update.** The [R16 proof candidate for Sun 78](SUN78_R16.md) raises the 18-entry count to 15 complete proof candidates and 3 partial results. The current 81-entry selection has 52 proposed proofs and three partial results. See the [current review](../catalog/review_81_dec28.csv) and [current 18-entry register](../catalog/project_18.csv). The Dec27 and R5 assessments are historical.\n\n"
