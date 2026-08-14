# OUTPUT 4: B�� SKILL Đ�� XU��T - T16/T17
## 8 Skills Hermes độc lập, sẵn sàng implement

**Ngày biên soạn:** 2026-08-14  
**Nguồn:** V6 Skill Synthesis  
**Tất cả 8 skills cần T�� VI��T (Core Intelligence Layer)** - không có skill off-the-shelf

---

## T��NG QUAN 8 SKILLS

| # | Skill Name | Type | Priority | Gaps Solved | Effort | Dependencies |
|---|------------|------|----------|-------------|--------|--------------|
| 1 | **research-methodology-mapper** | Tự viết | P0 | G11, G13, G14 | 4 tuần | T1-T15 inventory, V1+V3 KB |
| 2 | **disconfirmation-engine** | Tự viết | P0 | G13, G9 | 2 tuần | language-pivot-optimizer |
| 3 | **language-pivot-optimizer** | Tự viết | P0 | G14 | 3 tuần | VN glossaries, V1 operators |
| 4 | **anti-pattern-scanner** | Tự viết | P0 | G16, G18, G20 | 4 tuần | citation-verifier, ArchiveBox |
| 5 | **citation-verifier** | Tự viết | P0 | G1, G18 | 6 tuần | VN Legal MCPs, APIs |
| 6 | **vn-regulatory-tracker** | Tự viết | P0 | G24 | 4 tuần | Playwright scrapers, n8n |
| 7 | **evidence-synthesis-engine** | Tự viết | P1 | G21, G22 | 6 tuần | Ollama, embeddings |
| 8 | **saturation-detector** | Tự viết | P1 | G12 | 3 tuần | Entity extraction |

---

## SKILL 1: research-methodology-mapper (GPS FOR RESEARCH)
**File:** `research-methodology-mapper/SKILL.md`

### Trigger
- "how to research X"
- "methodology for Y question"
- "what tools for Z investigation"
- "plan research on ..."

### Input Schema
```json
{
  "question": "string (required) - Natural language research question",
  "domain": "enum [legal, academic, medical, investment, intelligence, threat_hunting, ux, audit, business, journalism, vn_general]",
  "budget_tier": "enum [free, under_50, under_200]",
  "depth": "enum [quick, standard, deep, systematic]",
  "language_requirements": "array[string] default [vi, en]"
}
```

### Process (7 steps)
1. **Classify Question** - LLM: question type (fact/causal/predictive/normative/exploratory), domain, complexity
2. **Select Methodology** - Map question type + domain → framework (PRISMA, ACH, PICO, Mosaic, JTBD, SATs, ISA)
3. **Map Tool Chain** - Methodology → capabilities → T1-T15 tool inventory
4. **Define Saturation** - Explicit criteria per methodology
5. **Generate Anti-Pattern Watchlist** - Domain-specific from V3 + T17
6. **Generate Disconfirmation Queries** - Via disconfirmation-engine (Skill 2)
7. **Output Plan** - Structured: methodology, tool chain, queries, saturation, watchlist, timeline

### Dependencies
- Required: Ollama qwen2.5:7b, T1-T15 inventory (Meilisearch/Qdrant), Methodology KB (V1+V3)
- Optional: disconfirmation-engine, language-pivot-optimizer

### Output Criteria
- Research plan (Markdown + JSON)
- Methodology justification with official source refs
- Tool chain with specific T1-T15 tools
- Measurable saturation criteria
- Domain-specific anti-pattern watchlist
- Disconfirmation queries (EN + VN + others)
- Timeline & budget estimate

### Stop Criteria
- Plan generated + validated against KB
- User confirms or requests revision

### Compliance
- Methodology refs cite V1 verified sources
- Tools only from verified T1-T15 inventory
- Methodology first, no tool fetishism

---

## SKILL 2: disconfirmation-engine (BIAS MITIGATION CORE)
**File:** `disconfirmation-engine/SKILL.md`

### Trigger
- "disconfirm this hypothesis"
- "find evidence against X"
- "red team my conclusion"
- "challenge my assumption"

### Input Schema
```json
{
  "hypothesis": "string (required)",
  "current_evidence": "array[string]",
  "domain": "string default general",
  "languages": "array[string] default [vi, en]",
  "intensity": "enum [light, standard, aggressive] default standard"
}
```

### Process (5 steps)
1. **Decompose Hypothesis** - Core claim, assumptions, predictions, boundary conditions
2. **Identify Disconfirmation Types** - Counter-example, Alternative explanation, Boundary violation, Assumption invalidation, Base rate neglect
3. **Generate Queries** - Per strategy + language: 3-5 targeted queries with operators (via language-pivot-optimizer)
4. **Prioritize** - Score by: impact if true, feasibility, novelty
5. **Format Output** - Strategy, queries (per language), rationale, priority

### Dependencies
- Required: Ollama qwen2.5:7b, language-pivot-optimizer (Skill 3)
- Optional: red-team-prompt-library

### Output Criteria
- 15-25 disconfirmation queries across languages
- Categorized by disconfirmation strategy
- Each query: search string, target engine, rationale, priority
- Ready to execute

### Stop Criteria
- Query set covers all strategies
- User can execute or request more

### Compliance
- Mandatory for all research plans (ICD 203)
- No confirmation bias - only contrary queries

---

## SKILL 3: language-pivot-optimizer (LANGUAGE BRIDGE)
**File:** `language-pivot-optimizer/SKILL.md`

### Trigger
- "translate query for VN search"
- "multi-language search strategy"
- "optimize query for [engine]"

### Input Schema
```json
{
  "base_query": "string (required)",
  "target_languages": "array[vi, en, zh, ru, ja, ko, fr, de, es] default [vi, en]",
  "target_engines": "array[google, bing, duckduckgo, brave, searxng, scholarly, vbp, gdn, voz, tinhte] default [google, searxng]",
  "domain": "string default general"
}
```

### Process (5 steps)
1. **Analyze Intent** - Entities, concepts, relations, question type, domain terminology
2. **Translate Terminology** - Domain-aware: legal (VN legal), medical (VN medical), tech (VN tech slang), business (VN biz)
3. **Apply Engine Operators** - site:, filetype:, inurl:, intitle:, AROUND(), date ranges, source:
4. **Generate Variants** - Broad, narrow, lateral, synonymous per language/engine
5. **Score & Rank** - Expected precision, recall, novelty, feasibility

### Dependencies
- Required: Ollama qwen2.5:7b, VN domain glossaries (legal, medical, tech, business, real estate, finance), Search operator reference (V1)
- Optional: DeepL/Google Translate API

### Output Criteria
- Optimized queries per language × engine
- Domain-terminology accurate (not literal)
- Engine operators correctly applied
- Variants: broad/narrow/lateral/synonymous
- Ranked with rationale

### Stop Criteria
- Query set for all requested language/engine pairs

### Compliance
- Mandatory multi-language (Zero-Trust)
- VN queries prioritized for VN-context

---

## SKILL 4: anti-pattern-scanner (QUALITY GATE)
**File:** `anti-pattern-scanner/SKILL.md`

### Trigger
- "scan my research for problems"
- "verify citations in this document"
- "check for bias in my findings"
- "validate evidence quality"

### Input Schema
```json
{
  "content": "string (required)",
  "scan_types": "array[hallucination, link_rot, seo_farm, confirmation_bias, single_source, authority_blindness, recency_bias, format_snobbery, citation_laundering, all] default [all]",
  "evidence_base": "array[string] (URLs/DOIs cited)"
}
```

### Process (7 steps)
1. **Extract Citations** - Parse DOIs, URLs, author-year, titles
2. **Verify Citations** - DOI.org, Crossref, OpenAlex, Semantic Scholar, URL accessibility (parallel)
3. **Scan Content Patterns** - LLM: AI tells, SEO farm signals, single-source dominance, missing disconfirmation
4. **Check Link Rot** - HEAD + ArchiveBox snapshot status
5. **Detect SEO Farms** - Text/code ratio, duplicate content, author signals, publishing velocity, ad density
6. **Bias Analysis** - Source diversity, recency distribution, confirmation language
7. **Generate Report** - Issue, location, severity, evidence, recommendation

### Dependencies
- Required: Ollama (anti-pattern prompt), citation-verifier (Skill 5), ArchiveBox, changedetection.io, HTTP client
- Optional: SEO analysis library, content similarity detection

### Output Criteria
- Report: issue type, location, severity (Critical/High/Medium/Low), evidence, fix
- Citation status: Verified / Hallucinated / Link Rot / Unverifiable
- Bias scores: Source diversity index, Recency bias index, Confirmation bias index
- Actionable remediation steps

### Stop Criteria
- All citations checked, all scan types completed
- Report generated

### Compliance
- Mandatory pre-publication gate
- Zero-tolerance for hallucinated citations
- Flag but don't auto-remove - human review

---

## SKILL 5: citation-verifier (TRUTH LAYER)
**File:** `citation-verifier/SKILL.md`

### Trigger
- "verify this citation"
- "check if this paper exists"
- "validate legal citation VN"
- "verify DOI/URL"

### Input Schema
```json
{
  "citation": "string (required)",
  "citation_type": "enum [doi, url, paper_title, legal_vn, legal_us, case_law, statute, auto] default auto",
  "deep_check": "boolean default true"
}
```

### Process (5 steps)
1. **Parse Citation** - Identify type, extract identifiers (DOI, PMID, arXiv, URL, case number, law number)
2. **Route to Verifier** - DOI→doi.org/Crossref/OpenAlex/Semantic Scholar; URL→HEAD/ArchiveBox/Wayback; Legal VN→VBPL/Tòa án/Công báo; Legal US→CourtListener/Justia
3. **Verify** - Execute per route, collect: exists, metadata, status, version history, treatment
4. **Assess Credibility** - Score: authority, peer-review, retraction, citation count, recency, domain relevance
5. **Format Result** - Verified/No, metadata, credibility score, warnings, access date

### Dependencies
- Required: HTTP + DOI.org/Crossref/OpenAlex/Semantic Scholar APIs, VN Legal MCPs (vn-vbpl-mcp, vn-court-mcp, vn-congbao-mcp), ArchiveBox, CourtListener
- Optional: Westlaw/LexisNexis, KeyCite/Shepard's

### Output Criteria
- Result: Verified / Hallucinated / Link Rot / Version Mismatch / Unverifiable
- Full metadata: title, authors, venue, year, DOI, URL, abstract
- Legal: current status (effective/amended/repealed), treatment history
- Credibility score (0-100) with breakdown
- Access timestamp

### Stop Criteria
- All routes attempted, result consolidated
- Timeout 30s per citation

### Compliance
- Legal: [NĐ-13/2023-VN] - authorized use only
- No automated legal advice - flag for lawyer
- Hallucinated citations: hard flag, never pass silently

---

## SKILL 6: vn-regulatory-tracker (VN COMPLIANCE)
**File:** `vn-regulatory-tracker/SKILL.md`

### Trigger
- "track regulatory changes in [sector]"
- "alert me on new VN laws"
- "monitor Bộ/ngành updates"

### Input Schema
```json
{
  "sectors": "array[string] default [all]",
  "sources": "array[string] default [congbao, vbpl, mof, moc, moit, sbv, mpi, most]",
  "frequency": "enum [realtime, hourly, daily, weekly] default daily",
  "alert_channels": "array[telegram, email, slack, n8n, markdown] default [markdown, telegram]"
}
```

### Process (7 steps)
1. **Fetch Sources** - RSS/HTML scrape: Công báo, VBPL, Bộ/ngành (Playwright, RSS)
2. **Extract Documents** - Title, number, date, issuing body, summary, full text link, effective date
3. **Classify Sector** - NLP: sector, topic, impact level (Ollama + VN legal taxonomy)
4. **Diff Versions** - Compare with previous → highlight new/amended/repealed (diff engine + VBPL history)
5. **Filter Relevance** - Match watchlist sectors + keywords → relevance score
6. **Generate Alert** - Executive summary + Diff + Impact + Action items
7. **Deliver** - Channels + knowledge base

### Dependencies
- Required: Playwright scrapers (Công báo, VBPL, Bộ TC, BXD, BCT, NHNN, MPI, BKHCN), RSS parsers, Ollama, Diff engine, n8n/Telegram
- Optional: VBPL API, Luatvietnam/Thuvienphapluat backup

### Output Criteria
- Daily/weekly digest (Markdown)
- Real-time alerts for high-impact
- Version diff for amended docs
- Sector-tagged searchable history
- Action item recommendations

### Stop Criteria
- Continuous daemon or scheduled
- User stops monitoring

### Compliance
- [NĐ-13/2023-VN] - Government public data only
- Respect robots.txt, rate limits
- Official sources only

---

## SKILL 7: evidence-synthesis-engine (COMPILER FOR RESEARCH)
**File:** `evidence-synthesis-engine/SKILL.md`

### Trigger
- "synthesize these findings"
- "create evidence map from sources"
- "resolve contradictions in evidence"
- "weight conclusions by evidence quality"

### Input Schema
```json
{
  "claims": "array[object{claim, source, evidence_type, credibility, stance}] required",
  "question": "string required",
  "methodology": "enum [GRADE, ACH, Mosaic, PRISMA, Legal, Custom] default Custom"
}
```

### Process (7 steps)
1. **Cluster Claims** - Semantic similarity → sub-questions/themes (embedding + clustering)
2. **Build Evidence Map** - Per cluster: supporting/contradicting/qualifying claims with sources
3. **Detect Contradictions** - Direct contradictions, qualification conflicts, methodology disputes
4. **Weight Evidence** - Methodology weighting: GRADE (design), ACH (consistency), Legal (hierarchy), Custom
5. **Resolve Conflicts** - Assess quality, recency, authority, convergence → resolution
6. **Generate Conclusions** - Confidence-weighted per sub-question + overall
7. **Identify Gaps** - Insufficient evidence → recommend next steps

### Dependencies
- Required: Ollama (synthesis prompts), Embedding (nomic-embed-text/BGE), Clustering (HDBSCAN/KMeans), Methodology weighting rules
- Optional: Living research platform (Obsidian plugin), Citation network analysis

### Output Criteria
- Evidence map: clusters → claims → sources → credibility → stance
- Contradiction map: conflicts → resolution → confidence
- Conclusions: claim + confidence (0-100) + summary + caveats
- Gap analysis: missing + recommended next steps
- Audit trail: conclusion → source claims

### Stop Criteria
- All clusters processed, contradictions resolved, conclusions generated
- User can request re-weighting

### Compliance
- Transparent weighting - methodology explicit
- No hidden bias - all claims visible
- Confidence �� probability - calibrated language

---

## SKILL 8: saturation-detector (STOP SIGNAL)
**File:** `saturation-detector/SKILL.md`

### Trigger
- "am I done searching?"
- "check saturation"
- "should I continue research?"

### Input Schema
```json
{
  "search_history": "array[object{query, results, entities, themes, timestamp}] required",
  "saturation_criteria": "object{min_iterations, no_new_entities_threshold, no_new_themes_threshold, source_diversity_min}",
  "methodology": "enum [systematic, rapid, exploratory, ach, mosaic] default exploratory"
}
```

### Process (5 steps)
1. **Extract Novelty** - Per iteration: new entities vs cumulative, new themes vs cumulative, new domains
2. **Compute Curves** - Cumulative entities, themes, iteration vs novelty rate
3. **Assess Saturation** - Criteria: N iterations with <threshold new entities/themes, source diversity met
4. **Check Methodology Rules** - PRISMA (exhaustive), ACH (all hypotheses tested), Mosaic (channel checks done)
5. **Generate Recommendation** - CONTINUE / SATURATED / PAUSE + rationale + suggested next queries

### Dependencies
- Required: Entity/theme extraction (Ollama), Novelty detection (embedding distance or set difference)
- Optional: Visualization (matplotlib/plotly)

### Output Criteria
- Status: CONTINUE / SATURATED / PAUSE
- Novelty curves
- Metrics: iterations, unique entities, unique themes, source domains, novelty rate
- Rationale
- If CONTINUE: suggested next queries/angles

### Stop Criteria
- Recommendation generated

### Compliance
- Never force stop - only recommend with evidence
- Methodology-aware

---

## DEPLOYMENT ROADMAP

### Phase 1: Foundation (Tuần 1-4)
| Week | Skill | Reason |
|------|-------|--------|
| 1-2 | language-pivot-optimizer (3) | Enables multi-language for all |
| 2-3 | disconfirmation-engine (2) | Bias mitigation core |
| 3-4 | research-methodology-mapper (1) | GPS for research |

### Phase 2: Quality Gates (Tuần 4-8)
| Week | Skill | Reason |
|------|-------|--------|
| 4-6 | citation-verifier (5) | Truth layer (needs VN MCPs) |
| 5-7 | anti-pattern-scanner (4) | Quality gate (uses citation-verifier) |
| 6-8 | vn-regulatory-tracker (6) | VN compliance (needs scrapers) |

### Phase 3: Synthesis & Control (Tuần 8-14)
| Week | Skill | Reason |
|------|-------|--------|
| 8-11 | evidence-synthesis-engine (7) | Compiler for research |
| 11-13 | saturation-detector (8) | Stop signal |

**Total: ~14 tuần cho 8 skills**

---

## INTEGRATION WITH T1-T15 SKILLS

| T16/T17 Skill | Uses T1-T15 |
|---------------|-------------|
| methodology-mapper | All (tool inventory) |
| disconfirmation-engine | T1-T5 (search), T11 (archive), T14 (video) |
| language-pivot-optimizer | T1-T5 (search engines) |
| anti-pattern-scanner | T11 (archive), T1-T15 (verification) |
| citation-verifier | T11 (archive), T12 (legal), T13 (academic) |
| vn-regulatory-tracker | T12 (VN legal), T15 (monitoring) |
| evidence-synthesis-engine | All (synthesizes outputs) |
| saturation-detector | All (monitors search streams) |

---

**OUTPUT 4 HOÀN THÀNH - 8 SKILLS SPEC FULL, READY TO IMPLEMENT**
