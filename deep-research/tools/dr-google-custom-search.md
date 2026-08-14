---
uid: tool-dr-google-custom-search
type: tool
name: Google Custom Search
aliases: ["Google Custom Search"]
url: https://developers.google.com/custom-search/v1/overview
category: search-api
subcategory: API
axis: T01
capability: Chỉ search trong sites đã config CSE
io: Query→JSON results
cost_model: freemium
pricing_notes: "100/day free, $5/1k"
status: active
verified: 2026-08-14
compliance: ["ok"]
difficulty: 2
platforms: ["web"]
rot_risk: medium
recheck: 2027-02-14
evidence_tier: inventory
source_raw: "[[raw/agent-output/deep-research/2026-08-14/OUTPUT_1_INVENTORY.md#T1: SEARCH ENGINES (14 tools)]]"
tags: ["verified-finding"]
---

# Google Custom Search

**Mô tả (1 câu):** Chỉ search trong sites đã config CSE. Input: Query → Output: JSON results.

**Giá & Free tier:** 100/day free, $5/1k — Freemium.

**Trạng thái:** Đang hoạt động (verified 2026-08-14).

**Tuân thủ:** [[compliance-ok]].

**Độ khó:** Vừa (cần config/API key)/5.

**Nền tảng:** [[platform-web]].

**Rủi ro link rot:** medium — rà soát lại trước 2027-02-14.

---

## Khái niệm liên quan
[[concept-dr-api-key]] • [[concept-dr-rate-limit]] • [[concept-dr-serp-api]] • [[concept-dr-structured-output]]

## Axis
[[axis-t01]]

## Nguồn gốc
[[raw/agent-output/deep-research/2026-08-14/OUTPUT_1_INVENTORY.md#T1: SEARCH ENGINES (14 tools)]]

## Ghi chú thực chiến
Cần tạo CSE trước, không full web
