---
name: cloudflare-email-routing
title: "自定义邮件地址与全收件路由"
description: "转发至已验证邮箱，并指定未匹配收件人的处理方式。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["电子邮件路由", "MX", "全部捕获"]
sources:
  - title: "Cloudflare Docs · Route emails"
    url: "https://developers.cloudflare.com/email-service/get-started/route-emails/"
  - title: "Cloudflare Docs · Email routing rules"
    url: "https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/"
---

# 自定义邮件地址与全收件路由

**帐户 → 计算 → 电子邮件服务 → 电子邮件路由**

转发至已验证邮箱，并指定未匹配收件人的处理方式。

- 选“加入域”（Onboard Domain），核对 MX 和用于 SPF、DKIM 的 TXT，再点完成。替换现有 MX 会改变整个域的收信去向。旧版入口为“电子邮件 → 电子邮件路由”。

- 在“目标地址”添加收件邮箱，打开验证邮件并点“验证电子邮件地址”。转发功能本身不提供外发 SMTP 邮箱。

- 选择域 → “路由规则 → 创建路由规则”。在邮件模式中填写 @ 前的部分，选择发送至电子邮件和已验证目标，保存。

![info@ → 启用的别名 → 已验证邮箱 / ifno@ → 全部捕获 → 丢弃](./assets/diagram.svg)

- 启用的具名规则优先。编辑“全部捕获”（Catch-all），可转发、交给 Worker 或丢弃。已停用的别名也会落入全收件规则。

- 用第三个邮箱试发。有些服务会隐藏从目标邮箱发给自己的邮件。检查目标垃圾邮件夹和规则状态。
