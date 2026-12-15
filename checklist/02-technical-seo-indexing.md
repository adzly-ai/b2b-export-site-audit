# Module 02: Technical SEO & Google Indexing / 技术 SEO 与谷歌收录底座 (20 Points)

> **Goal:** Publishing a page is not the same as entering Google's index. Eliminate crawl and indexing blockers before scaling content.

| ID | Check Item | Audit Type | How to Verify (Evidence Only) | Pass Criteria (5 pts) | Red Flag (0 pts) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **05** | **基础技术抓取阻断**<br>Crawl & Indexing Blockers | `automated_tech` (纯技术自动) | 运行 `scripts/quick_check.py` 或 `adzly.ai/tools/` 12 项实时探测 | HTTPS/HSTS 正常，`robots.txt`、Sitemap、Canonical 无冲突，无误设 `noindex` | 测试期遗留禁止抓取指令、Sitemap 报错或大量 Soft 404 |
| **06** | **核心产品页真实索引率**<br>Real Indexing Coverage | `automated_tech` (纯技术自动) | 查 GSC「网页 → 索引」面板或 URL Inspection API，对比已发页面与已入库数 | 主力分类页与核心产品页正常入库，无大批“已抓取但尚未编入索引” | 后台发了上百个页面，GSC 里只收录首页和寥寥数页 |
| **07** | **海外访问速度与结构化数据**<br>CWV Speed & JSON-LD Schema | `automated_tech` (纯技术自动) | PageSpeed Insights 海外节点测速 + DOM 校验 `H1` 与 `JSON-LD` | 海外节点首屏秒开，产品与 FAQ 具备规范 Schema 标记 | 首页塞满巨型视频与冗余插件，移动端打开超 5 秒 |
| **08** | **多语言规范配置**<br>Multilingual & `hreflang` | `hybrid` (技术取证+人工) | *(单语英文站默认满分)* 自动查子目录与双向 `hreflang`；人工审小语种术语 | 采用子目录集中权重（如 `/de/`、`/es/`），双向 `hreflang` 与 `x-default` 完整，术语地道 | 纯前端机翻插件凑数，工业参数与认证术语翻车 |

## Acceptance criteria

- **05** Check HTTPS, HSTS, robots rules, sitemap coverage, canonical URLs and indexing directives for conflicts.
- **06** Compare priority product and category URLs with Search Console indexing reports. Investigate excluded groups.
- **07** Review Core Web Vitals in target markets and validate structured data against visible page content.
- **08** For multilingual sites, verify reciprocal language links, the fallback locale and localized terminology.
