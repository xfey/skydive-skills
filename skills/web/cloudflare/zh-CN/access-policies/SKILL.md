---
name: cloudflare-access-policies
title: "Access 策略逻辑与优先级"
description: "组合包含、要求和排除规则，判断优先执行的操作。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["访问策略", "IdP", "规则组"]
sources:
  - title: "Cloudflare Docs · Policies"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/"
  - title: "Cloudflare Docs · Manage Access policies"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/policy-management/"
  - title: "Cloudflare Docs · Rule groups"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/groups/"
---

# Access 策略逻辑与优先级

**Zero Trust → 访问控制 → 策略 → 添加策略**

组合包含、要求和排除规则，判断优先执行的操作。

- 命名并选择允许、阻止、服务身份验证或绕过。保存后关联目标应用。修改可复用策略会影响所有关联应用。

- 包含条件至少匹配一项，多个邮箱是备选关系。要求条件增加必须满足的限制，如特定身份提供商或设备状态。

- 任一排除项命中就退出本策略，其他策略仍可授权。可在“策略 → 规则组”先组合备选条件，再要求满足该组。

![包含 · 任一 → 要求 · 全部 → 未命中排除 / 已排除 → 跳过本策略 → 下一策略](./assets/diagram.svg)

- 先依显示顺序评估绕过与服务身份验证，再依序评估阻止与允许。命中决策后停止。同组内具体拒绝应放在宽泛允许前。

- “绕过”同时取消匹配请求的 Access 验证及访问日志。自动化身份使用服务身份验证。通过策略测试器选择代表性身份测试。
