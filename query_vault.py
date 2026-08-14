#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Query Vault Engine - Trả lời 4 câu hỏi cốt lõi cho Research Vault
"""

import os
import glob
import json
import re
from pathlib import Path

VAULT_DIR = Path(__file__).parent.resolve()

def load_sources():
    sources = []
    p = VAULT_DIR / "knowledge" / "sources.jsonl"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    try:
                        sources.append(json.loads(line))
                    except Exception:
                        pass
    return sources

def load_findings(include_superseded=False):
    """Mặc định BỎ QUA record status=superseded — chúng được giữ trong
    findings.jsonl chỉ để làm vết audit, không còn là bằng chứng đang dùng
    (xem .hermes.md §31.5)."""
    findings = []
    p = VAULT_DIR / "knowledge" / "findings.jsonl"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    try:
                        rec = json.loads(line)
                    except Exception:
                        continue
                    if not include_superseded and rec.get("status") == "superseded":
                        continue
                    findings.append(rec)
    return findings

def parse_claim_file(path):
    try:
        content = path.read_text(encoding="utf-8")
        fm_match = re.search(r"^---\n(.*?)\n---", content, re.S)
        fm = {}
        if fm_match:
            fm_text = fm_match.group(1)
            for line in fm_text.splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    k = k.strip()
                    v = v.strip().strip('"').strip("'")
                    fm[k] = v
        
        # Get statement or title
        statement = fm.get("statement", "")
        if not statement:
            m = re.search(r"^#\s+(.*)$", content, re.M)
            if m:
                statement = m.group(1)
        
        status = fm.get("status", "proposed")
        superseded = fm.get("superseded_by", "")
        sources_str = fm.get("sources", "[]")
        sources_cnt = int(fm.get("independent_sources", "1")) if fm.get("independent_sources", "1").isdigit() else 1
        topic = fm.get("topic", "general")
        created = fm.get("created", "")

        return {
            "file": path.name,
            "id": fm.get("id", path.stem.upper()),
            "statement": statement,
            "status": status,
            "superseded_by": superseded,
            "sources_count": sources_cnt,
            "topic": topic,
            "created": created,
            "content": content
        }
    except Exception as e:
        return None

def load_claims():
    claims = []
    claims_dir = VAULT_DIR / "knowledge" / "claims"
    if claims_dir.exists():
        for p in claims_dir.glob("clm-*.md"):
            c = parse_claim_file(p)
            if c:
                claims.append(c)
    return claims

def load_verified():
    verified = []
    verified_dir = VAULT_DIR / "knowledge" / "verified"
    if verified_dir.exists():
        for p in verified_dir.glob("*.md"):
            c = parse_claim_file(p)
            if c:
                verified.append(c)
    return verified

def run_query():
    sources = load_sources()
    findings = load_findings()
    claims = load_claims()
    verified = load_verified()

    print("# 📊 BÁO CÁO TRUY VẤN RESEARCH VAULT\n")

    # Q1: Chúng ta biết gì bây giờ mà trước đây chưa biết?
    print("## 1. Chúng ta biết gì bây giờ mà trước đây chưa biết? (Thông tin mới nạp)")
    print(f"- **Tổng số nguồn đã nạp (Sources):** {len(sources)}")
    print(f"- **Tổng số quan sát nguyên tử (Findings):** {len(findings)}")
    print(f"- **Tổng số luận điểm/suy luận (Claims):** {len(claims) + len(verified)}")
    print("\n### 📍 Các tri thức/findings mới nhất:")
    recent_fnd = sorted(findings, key=lambda x: x.get("date", ""), reverse=True)[:5]
    for f in recent_fnd:
        print(f"  - **[{f.get('id')}]** ({f.get('date')}): {f.get('observation')} *(Nguồn: {f.get('source_id')})*")
    print()

    # Q2: Claim nào vững, claim nào mới chỉ thú vị nhưng chưa đủ bằng chứng?
    print("## 2. Claim nào vững, claim nào mới chỉ thú vị nhưng chưa đủ bằng chứng?")
    vung = verified
    thu_ti_chua_du = [c for c in claims if c["status"] == "proposed"]
    supported = [c for c in claims if c["status"] == "supported"]

    print(f"\n### 🛡️ Claim VỮNG (Đã Verified - ≥2 nguồn độc lập + BOSS duyệt) [{len(vung)}]:")
    if not vung:
        print("  *(Hiện chưa có claim nào ở lớp Verified - Toàn bộ đang chờ kiểm chứng độc lập hoặc chờ BOSS duyệt)*")
    else:
        for c in vung:
            print(f"  - **[{c['id']}]** {c['statement']} *(Topic: {c['topic']})*")

    print(f"\n### 🔬 Claim HỮU ÍCH (Supported - ≥2 nguồn ủng hộ, chờ duyệt) [{len(supported)}]:")
    if not supported:
        print("  *(Chưa có)*")
    else:
        for c in supported:
            print(f"  - **[{c['id']}]** {c['statement']}")

    print(f"\n### 💡 Claim MỚI THÚ VỊ BUT CHƯA ĐỦ BẰNG CHỨNG (Proposed) [{len(thu_ti_chua_du)}]:")
    if not thu_ti_chua_du:
        print("  *(Chưa có)*")
    else:
        for c in thu_ti_chua_du:
            print(f"  - **[{c['id']}]** {c['statement']} *(Nguồn độc lập: {c['sources_count']})*")
    print()

    # Q3: Nguồn và chủ đề nào thực sự hữu ích?
    print("## 3. Nguồn và chủ đề nào thực sự hữu ích?")
    # Thống kê nguồn
    src_fnd_count = {}
    for f in findings:
        sid = f.get("source_id", "Unknown")
        src_fnd_count[sid] = src_fnd_count.get(sid, 0) + 1
    
    top_srcs = sorted(src_fnd_count.items(), key=lambda x: x[1], reverse=True)
    print("### 📚 Top nguồn đóng góp nhiều Findings nhất:")
    if top_srcs:
        for sid, cnt in top_srcs[:5]:
            # find title
            stitle = sid
            for s in sources:
                if s.get("id") == sid:
                    stitle = f"{sid} ({s.get('title')})"
                    break
            print(f"  - **{stitle}:** {cnt} findings")
    else:
        print("  *(Chưa có dữ liệu thống kê)*")

    # Thống kê topic
    topics = {}
    for c in claims + verified:
        tp = c.get("topic", "general")
        topics[tp] = topics.get(tp, 0) + 1
    print("\n### 🏷️ Các chủ đề tập trung nghiên cứu nhiều nhất:")
    for tp, cnt in topics.items():
        print(f"  - **{tp}:** {cnt} claims")
    print()

    # Q4: Niềm tin cũ nào đã lỗi thời?
    print("## 4. Niềm tin cũ nào đã lỗi thời? (Superseded / Deprecated)")
    loi_thoi = [c for c in claims + verified if c.get("superseded_by") or c.get("status") in ["deprecated", "refuted"]]
    if not loi_thoi:
        print("  *(Hiện tại chưa có claim/niềm tin nào bị đánh dấu lỗi thời hoặc bị bác bỏ)*")
    else:
        for c in loi_thoi:
            print(f"  - **[{c['id']}]** {c['statement']} -> Thay thế bởi: {c.get('superseded_by')}")
    print()

if __name__ == "__main__":
    run_query()
