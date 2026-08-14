"""Kiem tra toan ven do thi claim <-> finding <-> source. CHI DOC, khong ghi gi.

Chay tu thu muc goc vault:
    $env:PYTHONIOENCODING="utf-8"; python audit_graph.py

Exit 0 = sach, exit 1 = co loi.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, ".")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

from ingest.schema import FINDINGS_FILE, load_sources_index, read_jsonl  # noqa: E402

loi = 0
recs = {r["id"]: r for r in read_jsonl(FINDINGS_FILE)}
alive = {i: r for i, r in recs.items() if r.get("status") != "superseded"}

print("== 2.1/2.2  Doi chieu HAI CHIEU claim <-> finding ==")
claim_files = sorted(Path("knowledge/claims").glob("clm-*.md"))
for f in claim_files:
    t = f.read_text(encoding="utf-8")
    m_id = re.search(r"^id:\s*(CLM-\d+)", t, re.M)
    if not m_id:
        print("  X", f.name, "- thieu truong id trong frontmatter")
        loi += 1
        continue
    cid = m_id.group(1)
    m = re.search(r"^findings:\s*\[(.*?)\]", t, re.M)
    listed = [x.strip() for x in m.group(1).split(",") if x.strip()] if m else []

    bad = []
    for fid in listed:
        r = recs.get(fid)
        if not r:
            bad.append(fid + " KHONG TON TAI")
        elif r.get("status") == "superseded":
            bad.append(fid + " DA SUPERSEDED -> " + str(r.get("superseded_by")))
        elif cid not in (r.get("claim_refs") or []):
            bad.append(fid + " khong khai nguoc " + cid)
    for i, r in alive.items():
        if cid in (r.get("claim_refs") or []) and i not in listed:
            bad.append(i + " khai thuoc " + cid + " nhung claim KHONG liet ke")

    print(("  X  " if bad else "  OK ") + cid + " findings=" + str(listed))
    for b in bad:
        print("        -> " + b)
    loi += len(bad)

print("\n== 2.3  Claim mo coi (khong finding nao do) ==")
for f in claim_files:
    t = f.read_text(encoding="utf-8")
    m = re.search(r"^findings:\s*\[(.*?)\]", t, re.M)
    if not m or not m.group(1).strip():
        print("  X " + f.name + " - khong co finding nao do")
        loi += 1
else:
    print("  (khong co claim mo coi)" if all(
        re.search(r"^findings:\s*\[(.+?)\]", f.read_text(encoding="utf-8"), re.M)
        for f in claim_files) else "")

print("\n== 2.5  Finding chua duoc claim nao dung (hang doi, KHONG phai loi) ==")
dung = set()
for f in claim_files:
    t = f.read_text(encoding="utf-8")
    m = re.search(r"^findings:\s*\[(.*?)\]", t, re.M)
    if m:
        dung |= {x.strip() for x in m.group(1).split(",") if x.strip()}
mo_coi = sorted(set(alive) - dung)
print("  " + str(len(mo_coi)) + "/" + str(len(alive)) + " finding chua vao claim nao: " + str(mo_coi))

print("\n== 2.4  Bo dem 'findings' trong sources.jsonl ==")
real = Counter(r["source_id"] for r in alive.values())
lech = 0
for line in open("knowledge/sources.jsonl", encoding="utf-8"):
    if not line.strip():
        continue
    d = json.loads(line)
    khai, that = d.get("findings", 0), real.get(d["id"], 0)
    if khai != that:
        print("  X " + d["id"] + ": khai " + str(khai) + ", thuc te " + str(that))
        lech += 1
loi += lech
print("  -> " + str(lech) + " nguon lech bo dem")

print("\n== 3.2  File raw/articles chua khai trong sources.jsonl ==")
declared = {(Path(".") / p).resolve() for p in load_sources_index().values()}
thieu = [p for p in sorted(Path("raw/articles").glob("*.md"))
         if p.resolve() not in declared]
for p in thieu:
    print("  X chua index: " + p.name)
loi += len(thieu)
print("  -> " + str(len(thieu)) + " file chua index")

print("\n== KET LUAN ==")
print("  " + ("SACH" if loi == 0 else str(loi) + " van de can xu ly"))
sys.exit(0 if loi == 0 else 1)
