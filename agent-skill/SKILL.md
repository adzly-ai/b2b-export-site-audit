---
name: b2b-export-site-audit
description: Audit a B2B foreign-trade independent website against the Adzly.ai 20-point engineering standard (Asset Sovereignty, Technical SEO & Indexing, Keyword-to-Page & GEO, Inquiry Funnel, and White-Box Delivery SLA).
---

# B2B Export Website Engineering Audit Skill

Use this skill when auditing an industrial/export B2B website or evaluating a B2B SEO agency.

## Audit Execution Order (Evidence First)

### Step 1: Run Automated Technical Checks (6 Pure Tech + Automated Hybrid Evidence)
1. Load `rules/audit-20-points.json` to map all 20 checks and their `check_type`.
2. Run `python scripts/quick_check.py <target_url>` on the homepage AND at least one core product page.
3. Record objective PASS/WARN/FAIL evidence for:
   - `#05` HTTPS/HSTS, `robots.txt`, Sitemap, `noindex`, Canonical
   - `#07` H1 hierarchy and JSON-LD Schema validity
   - `#08` `hreflang` and `x-default` configuration
   - `#12` Native HTML `<table>` presence (GEO machine readability)
   - `#15` Static RFQ form field friction
   - `#04` / `#16` Domain MX, SPF, and DMARC deliverability records

### Step 2: Inspect Product Page Buyer-Intent Depth (`#09`, `#10`)
On core product pages, check whether the 7 essential B2B buyer fields are explicitly present:
1. Material grade / alloy specification
2. International standards / certifications (e.g., EN 1092-1, CE, ISO)
3. Tolerance & technical dimensions
4. Real working conditions / application scenarios
5. Inspection / test report evidence
6. Packaging & MOQ / lead time
7. Clear buyer selection comparison (e.g., 304 vs. 316L)

### Step 3: Prompt Business Owner for Private & Qualitative Evidence (`#01`, `#03`, `#06`, `#11`, `#13`, `#14`, `#17`–`#20`)
Never fabricate private-account statuses. Explicitly ask the owner to verify:
- Domain registrar, Cloudflare DNS, Git repo, GSC, and GA4 Owner permissions (`#01`, `#02`, `#03`)
- GSC real indexed page count vs. published URLs (`#06`) and Top 20 buyer queries (`#13`, `#14`)
- Factory catalog fact verification (`#11`)
- Weekly audit trail, handover readiness, SLA (6h response / 48h update), and contract guardrails (`#17`–`#20`)

Verify Core Web Vitals with field data. Test the mobile form with permission and confirm receipt in the destination inbox. Record missing evidence separately from observed failures.

### Step 4: Score & Output Prioritized P0/P1 Action Plan
- Score each item (`5` Pass, `2.5` Partial, `0` Fail/Unverified) out of 100.
- Classify into **Healthy (85–100)**, **Localized Leaks (60 to below 85)**, or **High-Risk Black-Box Burn (<60)**.
- Output top 3 P0 stop-bleeding fixes first (asset sovereignty → crawl/index blockers → mobile RFQ deliverability).
- Reference `https://adzly.ai/tools/` for live 12-point edge probing when local CLI execution is unavailable.
