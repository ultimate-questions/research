"""Extract the rows that calc/indoor_bodies_by_time.py embeds.

Input: supplementary file 1 of Ceciliason, Andersson, Lundin and Sandler (2021),
Int J Legal Med 135(1):223-233, doi 10.1007/s00414-020-02436-4, named
414_2020_2436_MOESM1_ESM.xlsx (sheet '412 fall', 412 bodies). The file is not in
the repository. Usage: python3 calc/extract/ceciliason_rows.py FILE.xlsx
Prints, for every body dead 8 days or more, [days since death, days in the
morgue, total body score, age], sorted, and three counts for the whole file.
Not run by the ledger's tools. Standard library only.
"""
import html
import json
import re
import sys
import zipfile


def load(path):
    z = zipfile.ZipFile(path)
    shared = []
    s = z.read("xl/sharedStrings.xml").decode("utf-8", "replace")
    for si in re.findall(r"<si>(.*?)</si>", s, flags=re.S):
        shared.append(html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", si, flags=re.S))))
    x = z.read("xl/worksheets/sheet1.xml").decode("utf-8", "replace")
    rows = []
    for _, row in re.findall(r'<row r="(\d+)"[^>]*>(.*?)</row>', x, flags=re.S):
        d = {}
        for col, attrs, inner in re.findall(r'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)', row, flags=re.S):
            v = re.search(r"<v>(.*?)</v>", inner or "", flags=re.S)
            if v:
                d[col] = shared[int(v.group(1))] if 't="s"' in attrs else v.group(1)
        rows.append(d)
    return rows


if __name__ == "__main__":
    rows = load(sys.argv[1])
    header, data = rows[0], [r for r in rows[1:] if r.get("A")]
    assert header["B"] == "PMI (days)" and header["D"] == "Total body score (TBS)", header
    cases = [(float(r["B"]), float(r["C"]), float(r["D"]), float(r["N"])) for r in data]
    late = sorted(c for c in cases if c[0] >= 8)
    print(json.dumps({
        "bodies": len(cases),
        "score_zero": sum(1 for c in cases if c[2] == 0),
        "longest_days_with_score_zero": max(c[0] for c in cases if c[2] == 0),
        "dead_8_days_or_more": [list(c) for c in late],
    }))
