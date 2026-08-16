#!/usr/bin/env python3
"""
Audit Graph - Quét knowledge/verified/ để kiểm tra G3 và ngày verified.
Dùng cho lint vault: phát hiện claim verified thiếu verified date, thiếu promoted, v.v.
"""

import json
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any

VAULT_ROOT = Path(__file__).parent
VERIFIED_DIR = VAULT_ROOT / "knowledge" / "verified"
CLAIMS_DIR = VAULT_ROOT / "knowledge" / "claims"
SOURCES_FILE = VAULT_ROOT / "knowledge" / "sources.jsonl"
FINDINGS_FILE = VAULT_ROOT / "knowledge" / "findings.jsonl"


def load_jsonl(path: Path) -> List[Dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def parse_frontmatter(content: str) -> Dict[str, Any]:
    """Parse YAML frontmatter từ file markdown."""
    fm = {}
    if content.startswith("---"):
        end = content.find("---", 3)
        if end != -1:
            fm_text = content[3:end].strip()
            for line in fm_text.splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    fm[k.strip()] = v.strip().strip('"')
    return fm


def audit_verified():
    """Quét thư mục verified/ kiểm tra G3 và ngày verified."""
    print("=" * 60)
    print("AUDIT knowledge/verified/ — G3 CHECK")
    print("=" * 60)

    sources = {s["id"]: s for s in load_jsonl(SOURCES_FILE)}
    findings = {f["id"]: f for f in load_jsonl(FINDINGS_FILE)}

    verified_files = list(VERIFIED_DIR.glob("*.md"))
    print(f"\nTìm thấy {len(verified_files)} file trong verified/\n")

    issues = []
    ok_count = 0

    for vf in sorted(verified_files):
        if vf.name == ".gitkeep":
            continue

        content = vf.read_text(encoding="utf-8")
        fm = parse_frontmatter(content)

        claim_id = fm.get("id", "UNKNOWN")
        status = fm.get("status", "UNKNOWN")
        promoted = fm.get("promoted", "MISSING")
        verified_date = fm.get("verified", "MISSING")
        recheck_after = fm.get("recheck_after", "MISSING")
        approved_by = fm.get("approved_by", "MISSING")
        promoted_from = fm.get("promoted_from", "MISSING")
        independent_sources = fm.get("independent_sources", "MISSING")
        topic = fm.get("topic", "MISSING")
        tags = fm.get("tags", "MISSING")

        print(f"📄 {vf.name}")
        print(f"   ID: {claim_id} | Status: {status}")
        print(f"   Topic: {topic}")
        print(f"   Tags: {tags}")
        print(f"   Promoted: {promoted}")
        print(f"   Verified date: {verified_date}")
        print(f"   Recheck after: {recheck_after}")
        print(f"   Approved by: {approved_by}")
        print(f"   Promoted from: {promoted_from}")
        print(f"   Independent sources: {independent_sources}")

        # Kiểm tra G3
        g3_issues = []

        if status != "verified":
            g3_issues.append(f"❌ Status KHÔNG phải 'verified' (là '{status}')")

        if promoted == "MISSING":
            g3_issues.append("❌ Thiếu field 'promoted' (ngày BOSS duyệt)")

        if verified_date == "MISSING":
            g3_issues.append("❌ Thiếu field 'verified' (ngày verified)")

        if recheck_after == "MISSING":
            g3_issues.append("⚠️ Thiếu 'recheck_after' (mặc định +90 ngày từ promoted)")

        if approved_by == "MISSING" or approved_by != "BOSS":
            g3_issues.append("❌ Thiếu hoặc sai 'approved_by' (phải là 'BOSS')")

        if promoted_from == "MISSING":
            g3_issues.append("⚠️ Thiếu 'promoted_from' (CLM-xxxx nguồn)")

        # Kiểm tra independent_sources ≥ 2
        try:
            indep = int(independent_sources) if independent_sources != "MISSING" else 0
            if indep < 2:
                g3_issues.append(f"⚠️ independent_sources = {indep} (< 2, không đủ điều kiện G3)")
        except (ValueError, TypeError):
            g3_issues.append(f"⚠️ independent_sources không phải số: {independent_sources}")

        # Kiểm tra tag claim/verified
        if tags != "MISSING":
            tag_list = [t.strip() for t in tags.strip("[]").split(",")]
            has_verified_tag = any("claim/verified" in t for t in tag_list)
            if not has_verified_tag:
                g3_issues.append("⚠️ Thiếu tag 'claim/verified' trong tags")

        if g3_issues:
            issues.append((vf.name, claim_id, g3_issues))
            for iss in g3_issues:
                print(f"   {iss}")
        else:
            ok_count += 1
            print("   ✅ G3 OK")

        print()

    print("=" * 60)
    print(f"TỔNG KẾT: {ok_count}/{len(verified_files)} file G3 OK")
    print(f"Có vấn đề: {len(issues)} file")
    print("=" * 60)

    if issues:
        print("\n📋 CHI TIẾT VẤN ĐỀ:")
        for fname, cid, iss_list in issues:
            print(f"\n  {fname} ({cid}):")
            for iss in iss_list:
                print(f"    - {iss}")

    return issues


def audit_claims_vs_verified():
    """Đối chiếu claims/ và verified/."""
    print("\n" + "=" * 60)
    print("ĐỐI CHIẾU claims/ vs verified/")
    print("=" * 60)

    claim_files = list(CLAIMS_DIR.glob("*.md"))
    verified_files = {vf.stem: vf for vf in VERIFIED_DIR.glob("*.md") if vf.name != ".gitkeep"}

    print(f"\nClaims: {len(claim_files)} file")
    print(f"Verified: {len(verified_files)} file")

    for cf in sorted(claim_files):
        if cf.name == ".gitkeep":
            continue
        content = cf.read_text(encoding="utf-8")
        fm = parse_frontmatter(content)
        cid = fm.get("id", cf.stem)
        status = fm.get("status", "UNKNOWN")
        verified = fm.get("verified", "MISSING")

        in_verified = cid.replace("clm-", "").replace("-", "-") in " ".join(verified_files.keys())
        # Simpler: check if there's a verified file with same CLM number
        clm_num = re.search(r"(\d{4})", cid)
        if clm_num:
            num = clm_num.group(1)
            matching_verified = [v for v in verified_files if num in v]
            if matching_verified:
                print(f"  {cid} ({status}) → VERIFIED: {matching_verified[0]}")
            else:
                print(f"  {cid} ({status}) → CHƯA VERIFIED")
        else:
            print(f"  {cid} ({status}) → KHÔNG PARSE ĐƯỢC ID")


def main():
    audit_verified()
    audit_claims_vs_verified()


if __name__ == "__main__":
    main()