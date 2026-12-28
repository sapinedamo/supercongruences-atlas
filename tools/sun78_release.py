"""28 December 2026 Sun 78 update: a full-scope candidate and published supplement.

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
STATUS = 'Zenodo supplement published; HexagonMath submission pending'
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
    'and the next six cover another six. The new 46-page article adds one entry '
    '(295 prepared main-article pages across 13 manuscripts); the 105-page extended '
    'version is a supplement, not an additional preprint. All complete candidates '
    'remain subject to independent mathematical review.',
    '**Sun 78 — ' + TITLE + '.** Santiago Pineda Montoya (Colombia) and Vedran Menđušić '
    '(Croatia). [Scope and deposit status](' + DOC + '). Zenodo assigned the DOI '
    '10.5281/zenodo.25719697; the [supplement and reproducibility code](' + DOI + ') were published on 28 December 2026. '
    'HexagonMath submission has not been completed, so no publication identifier is asserted.',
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
        deposit_status=STATUS, locator=LOCATOR, hexagon_url='', pdf='',
        code_doi=DOI, remaining='Independent review and HexagonMath submission pending'))


def effective():
    return update(six.effective(), dict(
        status='complete-candidate',
        basis='28 December 2026 R16 complete proof candidate; Zenodo supplement published; independent review and HexagonMath submission pending.',
        six_paper='R16 Sun 78', six_identifier='', six_deposit_status=STATUS, six_code_doi=DOI))


def review_rows():
    return update(six.review_rows(), dict(status='proposed-proof', summary=SCOPE, argument=DOC, six_identifier=''))


def follow_rows():
    return update(six.follow_rows(), dict(status='proposed-proof', paper='R16 Sun 78, '+LOCATOR,
                                        scope=SCOPE, dependencies=CREDIT, argument=DOC, six_identifier=''))


def opening(table):
    pending = [[label, gap] for key, (label, gap) in six.PENDING.items() if key != ID]
    return [*INTRO,
            table(['Remaining partial entry','Remaining problem'], pending)]


def historical_opening(table, link):
    return [s.replace('catalog/project_18.csv','catalog/project_18_dec27.csv')
             .replace('[All 18 entries]','[All 18 entries on 27 December]')
             .replace('## The 18-entry project','## The 18-entry project (27 December snapshot)')
             .replace('## Four open entries','## Four partial entries (27 December snapshot)')
             for s in six.opening(table, link)]


def validate():
    p, e, r, f = project(), effective(), review_rows(), follow_rows()
    assert len(p) == 18 and Counter(x['coverage'] for x in p) == {'complete-candidate':15,'partial':3}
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
        'catalog/project_18_dec27.csv':six.csv_text(six.project()),
        'catalog/project_18.csv':six.csv_text(project()),
        'catalog/effective_status_dec28.csv':six.csv_text(effective()),
        'catalog/review_81_dec28.csv':six.csv_text(review_rows()),
        'catalog/partial_review_dec28.csv':six.csv_text(follow_rows())
    }


def review_notice():
    return "> **28 December 2026 update.** The [R16 proof candidate for Sun 78](SUN78_R16.md) raises the 18-entry count to 15 complete proof candidates and 3 partial results. The current 81-entry selection has 52 proposed proofs and three partial results. See the [current review](../catalog/review_81_dec28.csv) and [current 18-entry register](../catalog/project_18.csv). The Dec27 and R5 assessments are historical.\n\n"
