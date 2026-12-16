---
name: cloudflare-managed-waf
title: "托管规则集与 WAF 精细例外"
description: "部署托管防护，按规则 ID 处理已确认的误报。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["托管规则", "OWASP", "WAF"]
sources:
  - title: "Cloudflare Docs · Deploy a WAF managed ruleset in the dashboard"
    url: "https://developers.cloudflare.com/waf/managed-rules/deploy-zone-dashboard/"
  - title: "Cloudflare Docs · Add an exception in the dashboard"
    url: "https://developers.cloudflare.com/waf/managed-rules/waf-exceptions/define-dashboard/"
---

# 托管规则集与 WAF 精细例外

**域 → 安全性 → 设置 → Web 应用程序漏洞利用**

部署托管防护，按规则 ID 处理已确认的误报。

- 启用可用的托管规则集。Cloudflare 托管规则按单条检测，OWASP 核心规则集累计异常分数并与阈值比较。

- 到“安全规则 → 托管规则”，打开对应的 Execute 部署，编辑范围以限定主机或路径。保存前核对操作覆盖。

- 在“分析 → 事件”展开误报，记录服务、规则 ID、路径和方法。OWASP 需区分各计分项与最终评分规则。

![命中端点 → 例外 · ID A → 规则 B 仍执行 / 其他路径 → 执行规则集 → 规则 A 与 B](./assets/diagram.svg)

- 在“安全规则 → 创建 → 托管规则”选择例外。限定主机、路径和方法的最小组合，再选择规则集及规则，定位该 ID。

- 将例外排在对应 Execute 之前。整套规则的操作覆盖会影响所有匹配请求。复查邻近路径事件是否受到影响。
