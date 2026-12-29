"""Verify the fixed-catalogue accounting and public release files (offline).

This verifies catalogue integrity and checksums, not mathematical proofs.
Run from any directory with Python 3. No external dependencies.
"""
from pathlib import Path
from collections import Counter
from csv import DictReader
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(DictReader(f))

old = read("catalog/effective_status_sun_four_dec29.csv")
new = read("catalog/effective_status_hypergeom_dec29.csv")
assert len(old) == len(new) == 453
assert len({r["id"] for r in new}) == 453
assert [r["id"] for r in old] == [r["id"] for r in new]
assert Counter(r["catalogue"] for r in new) == {"main":411,"supplementary":42}
expected = {"earlier-full-claim":151,"complete-candidate":130,"partial":61,
            "unresolved":14,"scope-only":49,"refuted-or-discrepancy":44,
            "domain-or-version":4}
assert Counter(r["status"] for r in new) == expected
assert [(a["id"], a["status"], b["status"]) for a,b in zip(old,new)
        if a["status"] != b["status"]] == [("AT-061","partial","complete-candidate")]
intended = dict(expected, partial=60)
intended["earlier-full-claim"] = 152
assert Counter(r["intended_status"] for r in new) == intended
assert [r["id"] for r in new if r["status"] != r["intended_status"]] == ["AT-007"]
assert Counter(r["status"] for r in new if r["collection"] == "Z.-W. Sun 2019") == {
    "earlier-full-claim":4,"complete-candidate":37,"partial":29,
    "unresolved":9,"scope-only":7,"refuted-or-discrepancy":13,"domain-or-version":1}
papers = read("catalog/hypergeom_dec29_preprints.csv")
assert {r["paper"] for r in papers} == {"N22","N5","N9","N6"}
assert sum(int(r["pages"]) for r in papers) == 38
assert sum(bool(r["hexagon_url"]) for r in papers) == 3
assert all(r["zenodo_doi"] == "10.5281/zenodo.25765547" for r in papers)
for r in papers:
    for path, digest in (("pdf","pdf_sha256"),("submitted_source_zip","source_zip_sha256"),
                         ("reproducibility_zip","reproducibility_sha256")):
        if r[path]:
            assert sha256((ROOT / r[path]).read_bytes()).hexdigest() == r[digest], r[path]
links = read("catalog/hypergeom_dec29_links.csv")
assert len([r for r in links if r["strict_status"] == "outside-fixed-catalogue"]) == 6
assert len([r for r in links if r["catalogue_id"]]) == 2
print("OK: 453 unchanged IDs; strict and intended counts; six outside-catalogue source statements; four PDFs and source/check ZIP checksums.")
