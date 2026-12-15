# Module 04: Inquiry Funnel & RFQ Delivery / 询盘转化与三段漏斗闭环 (20 Points)

> **Goal:** Close the last mile from impression → click → delivered inquiry in the sales inbox.

| ID | Check Item | Audit Type | How to Verify (Evidence Only) | Pass Criteria (5 pts) | Red Flag (0 pts) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **13** | **流量词精准度排查**<br>Search Query Buyer Intent | `hybrid` (技术取证+人工) | GSC 拉取近 28 天 Top 20 搜索词与国家分布，由业务定性判断意图 | 以目标出口市场的商业采购词、型号规格词、供应商词为主 | 进来的全是学生查名词定义的泛科普词或非目标市场流量 |
| **14** | **高展示低点击页复盘**<br>High-Impression Low-CTR Iteration | `hybrid` (技术取证+人工) | GSC 筛选高曝光低 CTR 页面，结合 Git/快照核查近 30 天改版记录 | 结合真实搜索词补齐标题卖点与选型对比，持续拉升自然 CTR | 从不回头改旧页，只顾着机械发新博客凑数量 |
| **15** | **移动端 RFQ 表单体验**<br>Mobile RFQ UX & Usability | `automated_tech` (纯技术自动) | 经海外网络 + 手机视口（或 Playwright）亲测填写与提交全流程 | 必填项精简顺手、排版无错位、提交按钮无遮挡且有明确成功反馈 | 提交按钮被悬浮客服挡住，或强制填十几个繁琐字段逼退买家 |
| **16** | **发信送达与来源追踪**<br>Email Deliverability & Attribution | `automated_tech` (纯技术自动) | 查域名 SPF/DKIM/DMARC 配置 + 端到端测试提交询盘 | 3 分钟内直达业务收件箱（未进垃圾箱），自动记录来源页与关键词 | 未配好 SMTP/SPF/DKIM 导致静默丢信，或收信不知来源页面 |

## Acceptance criteria

- **13** Review top Search Console queries for buyer intent, model numbers and supplier terms in target markets.
- **14** Compare clicks and impressions before and after edits to high-impression pages with low click-through rates.
- **15** Test the RFQ form on a phone. Check required fields, button visibility and success feedback.
- **16** Send an authorized test inquiry and verify inbox receipt within three minutes, source URL and available campaign data.
