---
name: cloudflare-members
title: "成员邀请与权限策略"
description: "在适当范围授予角色，检查重叠授权。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["成员", "角色", "权限策略"]
sources:
  - title: "Cloudflare Docs · Manage"
    url: "https://developers.cloudflare.com/fundamentals/manage-members/manage/"
  - title: "Cloudflare Docs · Roles"
    url: "https://developers.cloudflare.com/fundamentals/manage-members/roles/"
---

# 成员邀请与权限策略

**帐户 → 管理帐户 → 成员 → 邀请成员**

在适当范围授予角色，检查重叠授权。

- 在添加电子邮件地址处输入一个或多个地址，逗号分隔。只有适用相同权限策略的收件人才一起邀请。

- 在添加权限策略中先选资源范围。站点管理可限定指定域，帐户级产品使用帐户范围。

- 选择该范围提供的角色，仔细阅读说明。域管理员可能包括帐户级资源。只需查看时选只读角色。

![成员 → 区域 A · 读取 → 查看记录 / 同一成员 → 区域 B · 编辑 DNS → 修改记录](./assets/diagram.svg)

- 同一成员在另一域需要不同权限时另建策略。授权会累积，窄范围策略无法抵消现有宽泛授权。

- 邀请成员后检查邀请状态。现有成员用“⋯ → 查看和编辑权限策略”。删除直接策略前核对组授权。
