# Module 01: Asset Sovereignty & Ownership / 账号主权与资产底座 (20 Points)

> **Goal:** Guarantee that domains, DNS, source code, analytics, and inquiry mailboxes remain 100% under the client's ownership—zero vendor lock-in.

| ID | Check Item | Audit Type | How to Verify (Evidence Only) | Pass Criteria (5 pts) | Red Flag (0 pts) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01** | **域名与 DNS 主控权**<br>Domain & DNS Ownership | `manual_qualitative` (纯人工核权) | 核查域名注册商与 Cloudflare / DNS 控制台的注册邮箱与最高管理员归属 | 登记在企业自有邮箱名下，老板掌握最高管理员权限 | 挂在建站公司、代运营或离职员工个人账号下 |
| **02** | **源码与架构独立性**<br>Source Code & Architecture | `hybrid` (技术取证+人工) | 技术识别是否绑定封闭 SaaS；人工核查 Git 仓库（`main` 分支与线上一致）及导出权 | 可随时完整导出无加密代码与数据，架构轻量干净 | 绑定封闭 SaaS 年费锁死，停费丢站或仅给打不开的压缩包 |
| **03** | **数据后台最高权限**<br>GSC & GA4 Owner Access | `manual_qualitative` (纯人工核权) | 登录 Google Search Console 与 GA4 查看用户权限列表 | 企业自有谷歌账号为 `Owner / 所有者`，第三方仅受限权限 | 老板从未登录过后台，只看代运营月底发的截图或 PDF |
| **04** | **企业自域名询盘邮箱**<br>Self-Hosted Inquiry Email | `hybrid` (技术取证+人工) | 技术核查 MX/SPF 与前端邮箱域名；人工查后端转发规则 | 绑定自有品牌域名邮箱，独立接收所有原始询盘 | 询盘先经第三方中转邮箱、代运营个人邮箱或公共免费邮箱 |

## Acceptance criteria

- **01** Verify that the business controls the registrar and DNS administrator accounts and recovery email.
- **02** Match the production revision to the repository and verify that the business can export the complete code and data.
- **03** Check that the business is a verified Search Console owner and a GA4 administrator. Limit agency access to its tasks.
- **04** Check MX and SPF records and follow a test inquiry to a company-controlled mailbox.
