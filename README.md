# B2B Export Website Engineering Audit (`b2b-export-site-audit`)

English | [简体中文](./README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-1F2937?style=flat-square)](./LICENSE)
[![Standard: 20 Points](https://img.shields.io/badge/Standard-20--Point%20Audit-EA580C?style=flat-square)](#20-point-engineering-audit-framework)
[![Live 30s Check](https://img.shields.io/badge/Live%20Web%20Tool-adzly.ai%2Ftools-166534?style=flat-square)](https://adzly.ai/tools/)

An open-source **20-point engineering audit standard**, **lightweight Python CLI checker**, **AI Agent Skill (`SKILL.md`)**, and **interactive Excel scorecard** for B2B foreign-trade independent websites—maintained by **[Adzly.ai](https://adzly.ai)**.

> **Core Philosophy:** Stop judging B2B SEO agencies by monthly article counts or polished slide decks. Audit verifiable engineering evidence across asset ownership, Google indexation, GEO readiness, mobile RFQ deliverability, and white-box handovers.

---

## What's Inside

1. **20-Point White-Box Audit Specs (`checklist/`):** 5 engineering modules (4 checks each, 100 points total), clearly distinguishing pass criteria vs. red flags.
2. **Automated vs. Human Audit Taxonomy (`rules/audit-20-points.json`):** Machine-readable JSON classifying all 20 items into **6 fully automated technical checks**, **8 hybrid (auto-evidence + human judgment) checks**, and **6 manual/qualitative checks**.
3. **Runnable Python CLI (`scripts/quick_check.py`):** Instant local probe for HTTPS/HSTS, `robots.txt`, Sitemap, `noindex`, Canonical, `H1`, `JSON-LD` Schema, `hreflang`, native HTML spec tables (GEO readiness), and MX/SPF/DMARC email deliverability records.
4. **AI Agent Skill (`agent-skill/SKILL.md`):** Drop into Claude Code, Cursor, or OpenClaw workflows to run structured B2B website audits.
5. **Interactive Excel Scorecard (`templates/`):** Ready-to-use `.xlsx` workbook with dropdown scoring, dynamic module radar chart, and rectification tracker for export business owners.

---

## Quick Start

### Option 1: Zero-Install 30-Second Live Scan (Web)
Run our 12-point live edge technical probe (no login required):  
👉 **[https://adzly.ai/tools/](https://adzly.ai/tools/)**

### Option 2: Run the Open-Source CLI Locally
```bash
git clone https://github.com/adzly-ai/b2b-export-site-audit.git
cd b2b-export-site-audit
# Zero mandatory dependencies (Python 3.9+ stdlib); optional on Windows for DNS:
# pip install -r scripts/requirements.txt

# Audit a homepage or key product page
python3 scripts/quick_check.py https://example.com --markdown audit_report.md
```

The CLI collects public evidence for selected checks. It counts tables and form fields in the initial HTML. Verify specifications against the catalog, indexing in Search Console, performance with field data, and actual delivery with a test inquiry. A passing scan does not establish a score out of 100.

### Option 3: Download the Excel Scorecard
Download [`templates/Adzly_外贸独立站工程化验收自查表_2026.xlsx`](./templates/Adzly_外贸独立站工程化验收自查表_2026.xlsx) (or grab it from the [**v1.0.0 release**](https://github.com/adzly-ai/b2b-export-site-audit/releases/tag/v1.0.0) page) to score your site or evaluate a prospective SEO agency in 15 minutes.

---

## 20-Point Engineering Audit Framework

| Module | Points | Automated Tech | Hybrid (Tech + Human) | Manual / Qualitative | Spec File |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **1. Asset Sovereignty & Ownership** | 20 | — | #02, #04 | #01, #03 | [01-asset-sovereignty.md](./checklist/01-asset-sovereignty.md) |
| **2. Technical SEO & Google Indexing** | 20 | #05, #06, #07 | #08 | — | [02-technical-seo-indexing.md](./checklist/02-technical-seo-indexing.md) |
| **3. Keyword-to-Page, Specs & GEO** | 20 | #12 | #09, #10 | #11 | [03-keyword-page-and-geo.md](./checklist/03-keyword-page-and-geo.md) |
| **4. Inquiry Funnel & RFQ Delivery** | 20 | #15, #16 | #13, #14 | — | [04-inquiry-funnel.md](./checklist/04-inquiry-funnel.md) |
| **5. White-Box Delivery & SLA** | 20 | — | #17 | #18, #19, #20 | [05-whitebox-delivery-sla.md](./checklist/05-whitebox-delivery-sla.md) |
| **Total** | **100** | **6 checks** | **8 checks** | **6 checks** | [`rules/audit-20-points.json`](./rules/audit-20-points.json) |

### Scoring Tiers

Score each of the 20 items as 5 (pass), 2.5 (partial) or 0 (failed or unverified). Label missing evidence separately so the owner knows what to verify.

- **85 – 100 (Healthy Engineering State):** Clean asset ownership, solid indexing & GEO structure, repeatable white-box cadence. Ready to scale long-tail scenarios and multilingual markets.
- **60 to below 85 (Localized Leaks):** Basic traffic exists, but conversion leaks at indexing blockers, thin product specs, or broken mobile RFQ forms. Stop scaling ad spend and patch red-flag items first.
- **Below 60 (High-Risk Black-Box Burn):** Likely trapped in locked assets, filler content, and zero-indexation burn. Reclaim domain/Git/GSC/GA4 ownership immediately before rebuilding.

---

## Using with AI Coding Agents

Load [`agent-skill/SKILL.md`](./agent-skill/SKILL.md) alongside [`rules/audit-20-points.json`](./rules/audit-20-points.json) in Claude Code, Cursor, or your agent orchestrator. The skill instructs the agent to run `quick_check.py` for objective checks first, then prompt the business owner only for private-account and qualitative checks (#01, #03, #11, #18–#20).

---

## Maintained By

**[Adzly.ai](https://adzly.ai)** — AI Agent-driven B2B export website, Google SEO & GEO engineering (Shenzhen, China).  
- Free 12-point live technical probe: [https://adzly.ai/tools/](https://adzly.ai/tools/)
- Founder: Max ([@maxxu6699](https://x.com/maxxu6699)) · [LinkedIn](https://www.linkedin.com/company/adzly-ai)
