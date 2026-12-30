"""Reproduce the targeted register from the dated catalogue and review CSV."""
from collections import Counter
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    'prior-full':'Earlier coverage',
    'proposed-proof':'Proposed proof',
    'refuted':'Counterexample to a clause',
    'partial':'Partial result',
    'unresolved':'Unresolved in this review',
    'scope':'Domain issue',
}


def read(name):
    with (ROOT/'catalog'/(name+'.csv')).open(encoding='utf8',newline='') as src:
        return list(csv.DictReader(src))


records = read('review_81')
index = {r['id']:r for r in records}
batch = [r for r in records if r['cohort']!='additional']
extra = [r for r in records if r['cohort']=='additional']
sun = [r for r in batch if r['id'].startswith('SUN19-')]


def validate():
    assert len(records)==len(index)==83 and len(batch)==81 and len(sun)==55
    follow=read('partial_review_30')
    assert len(follow)==len({x['id'] for x in follow})==30
    assert {r['id'] for r in follow if r['selection']=='outside the 81'}=={'AT-255'}
    for row in follow:
        if row['id']!='AT-255':
            current=index[row['id']]
            assert current['status']==row['status'] and current['argument']==row['argument']
        assert (ROOT/row['earlier_note']).is_file() and (ROOT/row['argument']).is_file()
    assert sum(r['status']=='proposed-proof' for r in follow)==12
    assert sum(r['status']=='partial' for r in batch)==18
    base={r['id']:r for r in read('combined_progress')+read('supplementary_sources')}
    old={r['group_id'] for r in read('proposal_groups') if r['classification']=='partial'}
    prev={r['id'] for r in read('unlinked')}|{f'DUAL-{i:02}' for i in (*range(2,10),13)}
    assert len(old)==14 and len(prev)==67 and old.isdisjoint(prev)
    assert {r['id'] for r in batch if r['cohort']=='partial'}==old
    assert {r['id'] for r in batch if r['cohort']=='unlinked'}==prev
    assert {r['id'] for r in extra}=={'AT-296','AT-250'}
    assert {r['id']:r['family'] for r in records if r['id']!=r['family']}=={
        'AT-249':'AT-116','AT-298':'AT-252','AT-296':'AT-250'}
    for r in records:
        b=base[r['id']]
        assert r['number']==b['original_number'] and r['original_url']==b['original_url']
        assert r['collection']==b['original_source'] and r['reference'].startswith('https://')
        assert r['summary'] and r['status'] in LABELS and '|' not in r['summary']
        assert (ROOT/r['argument']).is_file()
        assert index[r['family']]['status']==r['status']
    assert len({r['family'] for r in batch})==79


def summary(table):
    cohorts=[[r for r in batch if r['cohort']==key] for key in ('partial','unlinked')]
    counts=[Counter(r['status'] for r in rows) for rows in cohorts+[batch,sun]]
    t=[[v,*[c[k] for c in counts]] for k,v in LABELS.items()]
    t.append(['**Total**',*[f'**{sum(c.values())}**' for c in counts]])
    return table(['Outcome','Previously partial','Previously unlinked','All reviewed','Sun 2019 subset'],t)


def opening(table):
    validate()
    n=sum(r['status']=='proposed-proof' for r in batch)
    families=len({r['family'] for r in batch if r['status']=='proposed-proof'})
    ns=sum(r['status']=='proposed-proof' for r in sun)
    return ['## Review of 81 entries',
        f'**{n} entries have proposed proofs across {families} families.** Of these, {ns} are in Sun’s 2019 collection. [Read all decisions](docs/REVIEW_81.md) · [Download the register](catalog/review_81.csv) · [GPU calculations](docs/COMPUTATION_81.md)',
        summary(table),
        'The Sun column is a subset of the 81. The two pairs of editions reduce 81 records to 79 families. The [base-216 calculation](docs/R24_81.md) also covers two additional records outside the table. Sun 29 already had coverage. Sun 65 has a domain ambiguity at 5.',
        'Proposals require independent review. A counterexample concerns the indicated clause as printed. Other parts can remain unresolved. Partial results include lower precision and restricted domains. A search without a match does not establish priority.',
        'The individual source tables below include this review. The two charts and chronology in the following sections describe the earlier programme and its priority audit. Their unit is a result group, so adding the new source-entry totals to those counts would double-count results.']


def document(table,link):
    validate()
    blocks=['# Review of the 14 partial and 67 previously unlinked entries',
        'The recovery audit withdraws the SUN19-053 witness and identifies the existing SUN19-098 corrected proof proposal. The decisions below are the dated historical snapshot. [Current recovery and credit](RECOVERY_44.md).',
        '[Atlas](../README.md#review-of-81-entries) · [Register](../catalog/review_81.csv) · [Source tables](../README.md#source-index)',
        '26 December 2026. The selection consists of the 14 partial groups of the earlier register, each with a single ID, plus the 58 previously unlinked main entries and nine supplementary dual-sequence entries. Sun’s 2019 collection accounts for 55 of the 81. The comparison uses the original numbers, prime domains, weights, cutoffs and precision. The register preserves earlier dated contributions in the main tables. Literature searches and the manuscript comparisons cannot establish that no other proof exists.',
        summary(table),
        f'There are 79 families after merging AT-116 with AT-249 and AT-252 with AT-298. Of the {sum(x["status"]=="proposed-proof" for x in batch)} proposals, {len({x["family"] for x in batch if x["status"]=="proposed-proof"})} are distinct at this level. The two additional records are one further family. These are source-level decisions. A proposed proof covers every part of the indicated source statement according to the argument supplied. It remains subject to verification of the proof and its inputs.',
        'Sun 29 was already covered and was left as a cross-reference. AT-032 was already a recorded discrepancy. Sun 65 is kept apart because the last comparison and its table suggest different prime domains. A false component does not resolve the surviving components. Statements depending on the transfer or crystalline comparison arguments retain those dependencies in their proof notes.',
        'The non-strict bound in Sun 15(iii) agrees with the [author copy, page 13](https://www.researchgate.net/profile/Zhi-Wei-Sun/publication/336577970_Open_Conjectures_on_Congruences/links/5da8771092851caa1babda58/Open-Conjectures-on-Congruences.pdf#page=13). See [new derivations](MORE_SUN.md), [the two-thirds cutoff](MORE_TOWERS.md) and [the correction to Sun 54](HEXAGON_00907.md). The [additional period comparisons](../catalog/period_comparisons.csv) are counted separately.',
        '## Reading order',
        'The [follow-up review](PARTIAL_REVIEW.md) identifies the eleven promotions within the 81 and one additional promotion outside it, the remaining partial results and the overlap between 18 and 6.7. The [three device checks](../tools/partial_review/README.md) include the extension to ten million for SW-unit.',
        'For the earlier scope, start with the direct [counterexamples and device results](COMPUTATION_81.md), [Sun 82](SUN82.md) and the [two dual-sequence proofs](DUAL_81.md). The main dependencies to check in the other proposals are the [CM transfer](TOWERS_81.md), [quadratic endpoints](LUCAS_81.md), [Cartier calculation](R24_81.md), [inert comparison](MOMENTS_81.md) and [formal parameter](G_81.md). See [remaining bounds](RESIDUAL_81.md) for the first digits and unrestricted problems.',
        '## Source decisions']
    def row(r):
        url=r['original_url']
        if url.endswith('1803.10051'):url+='v7'
        return [link(r['id'],url),link(LABELS[r['status']],r['argument'][5:] if r['argument'].startswith('docs/') else '../'+r['argument']),r['summary'],link('Source',r['reference'])]
    for caption,rows in [('Sun 2019',sun),('Other source entries',[r for r in batch if r not in sun]),('Additional coverage outside the 81',extra)]:
        blocks.extend(['### '+caption,table(['Original statement','Argument or check','Scope','Reference'],[row(r) for r in rows])])
    blocks+=['## Reproduction',
        'Use Python 3.10 or later and SymPy with assertions enabled. Run from the repository root. The two portable GPU driver modes below check CPU samples only. The [CUDA instructions and receipts](COMPUTATION_81.md#reproduction) describe the hardware runs separately. Algebraic certificates, numerical checks and a verification of all theoretical arguments are different levels of evidence.',
        '~~~sh\npython3 tools/render_readme.py --check\npython3 tools/audit_catalog.py\n'+'\n'.join('python3 tools/'+s+'.py' for s in (
        'check_early81','check_sun82','check_middle_81','check_hankel_81','check_remaining_81','check_frontier_81','check_jets_81','lucas81_cm','lucas81_residues','verify_towers_81','verify_r24_81','g81','scan_trinomial_81','sw_unit_81','check_00907','periods82','check_quartic82','check_catalan82','check_sun82extra','check_towers82','check_harmonic54','check_sun27_82','check_base48'))+'\n~~~',
        'The earlier public-source matrix and proposal-group CSV are preserved as the baseline. Use the review CSV for the latest disposition of these IDs. AI-assisted research and code were used in this review. The notes record proposals, without a claim of formal verification, independent peer review or first publication.']
    return '\n\n'.join(blocks)+'\n'


if __name__=='__main__':
    validate()
    print('81 reviewed entries plus two additional source records.')
    print(Counter(r['status'] for r in batch))
