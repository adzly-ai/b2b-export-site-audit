# Module 03: Keyword-to-Page, Specs & GEO / 词页工程、产品页与 GEO 适配 (20 Points)

> **Goal:** Replace generic AI filler blogs with buyer-ready specification pages built for both Google Search and AI engines (ChatGPT, Perplexity).

| ID | Check Item | Audit Type | How to Verify (Evidence Only) | Pass Criteria (5 pts) | Red Flag (0 pts) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **09** | **“一簇一页”词页映射**<br>Intent-to-Page Mapping | `hybrid` (技术取证+人工) | 相似度扫描查套娃页；人工对照关键词表与栏目映射 | 品类词→分类页、规格词→产品页、工况词→方案页、选型词→指南页 | 词全塞首页，或几十个型号页只改编号、文案 90% 雷同 |
| **10** | **核心产品页 7 项必备字段**<br>7 Essential B2B Spec Fields | `hybrid` (技术取证+人工) | 随机抽检 3 个主力产品页，对照海外采购顾虑逐项核验 | 齐备材质牌号、标准号（EN 1092-1/CE/ISO）、公差、应用场景、测试报告、包装与交期 | 只有白底图 + 孤零零型号表 + “High Quality, Best Price” |
| **11** | **事实核验与原创专业度**<br>Catalog Fact-Checking | `manual_qualitative` (纯人工定性) | 核对技术参数与认证是否经由工厂原始画册与行业编辑逐项确认 | 参数、认证、工况边界无硬伤，能回答真实选型对比（如 304 vs 316L） | 纯 AI 批量生成空洞科普水文，甚至编造工厂没有的认证 |
| **12** | **GEO（AI 搜索）机器可读性**<br>GEO Machine Readability | `automated_tech` (纯技术自动) | 运行 `quick_check.py` 检测原生 HTML `<table>` 占比与结构化问答块，并测试 AI 引用 | 参数用原生 HTML 表格（非图片），每 300–500 字配有边界清晰的独立问答模块 | 参数表全切成一张大图，大模型与搜索引擎无法抽取引用 |

## Acceptance criteria

- **09** Map each query cluster to the appropriate category, product, application or selection guide.
- **10** Look for grade, standards, tolerances, use cases, test evidence, packaging and lead time.
- **11** Match claims to the factory catalog and confirm the page explains trade-offs and operating limits.
- **12** Inspect source HTML for specification tables and self-contained answers with clear conditions.
