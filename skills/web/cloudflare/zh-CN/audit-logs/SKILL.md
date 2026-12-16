---
name: cloudflare-audit-logs
title: "审核日志筛选与资源历史"
description: "查明帐户资源的修改者，区分直接编辑与后续自动操作。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["审核日志", "资源历史", "操作者"]
sources:
  - title: "Cloudflare Docs · Audit Logs - version 2"
    url: "https://developers.cloudflare.com/fundamentals/account/account-security/audit-logs/"
  - title: "Cloudflare Docs · Review audit logs - v1"
    url: "https://developers.cloudflare.com/fundamentals/account/account-security/review-audit-logs/"
---

# 审核日志筛选与资源历史

**帐户 → 管理帐户 → 审核日志**

查明帐户资源的修改者，区分直接编辑与后续自动操作。

- 选择资源所属帐户。按观察到的变更时间缩小范围。审核日志记录配置活动，访客阻止记录见安全性事件。

- 在审核日志 v2 检查操作者、动作、资源及结果。对照面板与 API 活动。成员操作后可能出现系统自动事件。

- 展开条目，在相关用户、资源或动作旁选择筛选或排除。分析图和表格共用时间及筛选条件。

![成员 → 面板编辑 → 用户事件 / 自动流程 → 关联更新 → 系统事件](./assets/diagram.svg)

- 选择“历史记录”查看同一资源的多次更新。选择较早条目可并排比较变更字段，尤其适合追踪重命名。

- v2 面板可查询最近 90 天，日志保留 18 个月。更早的条目需查审核 API 或现有 Logpush 归档。旧版视图可下载 CSV。
