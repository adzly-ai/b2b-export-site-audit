# 外贸 B2B 独立站工程化验收标准与检测工具（`b2b-export-site-audit`）

[English](./README.md) | 简体中文

由 **[Adzly.ai](https://adzly.ai)** 开源维护的 **20 项外贸独立站工程化验收标准**、**轻量 Python CLI 检测脚本**、**AI Agent 审计规范（`SKILL.md`）** 与 **可自动算分的 Excel 自查模板**。

> **核心理念：** 不听口头汇报、不看“本月发了多少篇水文”，只核查后台证物。把资产主权、谷歌收录、GEO 机器可读性、移动端询盘送达与白盒留痕拆成可验证的 20 项工程底线。

---

## 仓库包含什么

1. **5 大模块 20 项白盒标准（`checklist/`）：** 涵盖账号主权、技术 SEO 与收录、词页工程与 GEO、询盘漏斗闭环、白盒交付 SLA（每项 5 分，满分 100 分）。
2. **技术自动 vs 人工定性分类规则（`rules/audit-20-points.json`）：** 机器可读 JSON，清晰界定 **6 项纯技术自动检测**、**8 项技术取证+人工定性**、**6 项纯人工/主观核验**。
3. **本地可运行 Python 检测脚本（`scripts/quick_check.py`）：** 一键探测目标页面的 HTTPS/HSTS、`robots.txt`、Sitemap、`noindex`、Canonical、`H1`、`JSON-LD`、`hreflang`、原生 HTML 表格数量（GEO 核心）以及 MX/SPF/DMARC 邮件送达解析。
4. **AI Agent 审计 Skill（`agent-skill/SKILL.md`）：** 可直接接入 Claude Code / Cursor / OpenClaw，让 AI 按工程标准自动完成外贸独立站初筛。
5. **交互式 Excel 自查表（`templates/`）：** 内置下拉打分、条件格式高亮、五维雷达图与整改跟踪表，适合外贸老板直接开会验收。

---

## 快速开始

### 方式一：30 秒免安装在线体检（推荐外贸老板）
免登录直接输入域名，实时探测 12 项技术与 GEO 底座指标：  
👉 **[https://adzly.ai/tools/](https://adzly.ai/tools/)**

### 方式二：本地运行 Python CLI 脚本
```bash
git clone https://github.com/adzly-ai/b2b-export-site-audit.git
cd b2b-export-site-audit
# Zero mandatory dependencies (Python 3.9+ stdlib); optional on Windows for DNS:
# pip install -r scripts/requirements.txt

python3 scripts/quick_check.py https://example.com --markdown audit_report.md
```

脚本只采集公开证据。表格数量无法说明参数是否正确，邮件解析正常也无法证明询盘已送达。请对照产品画册、Search Console 索引报告、真实用户性能数据和测试询盘补齐证据后再评分。

### 方式三：下载 Excel 交互式自查表
直接下载 [`templates/Adzly_外贸独立站工程化验收自查表_2026.xlsx`](./templates/Adzly_外贸独立站工程化验收自查表_2026.xlsx)（或前往[正式发布页](https://github.com/adzly-ai/b2b-export-site-audit/releases/tag/v1.0.0)下载），花 15 分钟对照后台逐项打分。

---

## 20 项工程化验收总览（6 纯技术 + 8 混合 + 6 纯人工）

| 验收模块 | 满分 | 纯技术自动 | 技术取证 + 人工定性 | 纯人工 / 主观判断 | 详细标准 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **模块一：账号主权与资产底座** | 20 | — | #02, #04 | #01, #03 | [01-asset-sovereignty.md](./checklist/01-asset-sovereignty.md) |
| **模块二：技术 SEO 与谷歌收录底座** | 20 | #05, #06, #07 | #08 | — | [02-technical-seo-indexing.md](./checklist/02-technical-seo-indexing.md) |
| **模块三：词页工程、产品页与 GEO** | 20 | #12 | #09, #10 | #11 | [03-keyword-page-and-geo.md](./checklist/03-keyword-page-and-geo.md) |
| **模块四：询盘转化与三段漏斗闭环** | 20 | #15, #16 | #13, #14 | — | [04-inquiry-funnel.md](./checklist/04-inquiry-funnel.md) |
| **模块五：白盒工程交付与防划水机制** | 20 | — | #17 | #18, #19, #20 | [05-whitebox-delivery-sla.md](./checklist/05-whitebox-delivery-sla.md) |

---

每项通过得 5 分，部分通过得 2.5 分，未通过或缺少证据得 0 分。缺少证据请另记为“待核实”。总分 85 分及以上为健康工程态，60 分及以上且不足 85 分为局部漏水态，低于 60 分为高危空转态。

## 出品与维护

**[Adzly.ai](https://adzly.ai)**（深圳）—— AI Agent 驱动的外贸 B2B 独立站建设与工程化白盒代运营（Google SEO & GEO）。  
- 免费 30 秒 12 项技术探测：[https://adzly.ai/tools/](https://adzly.ai/tools/)
- 创始人：Max（X: [@maxxu6699](https://x.com/maxxu6699) · [LinkedIn](https://www.linkedin.com/company/adzly-ai)）
