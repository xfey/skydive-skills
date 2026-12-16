---
name: cloudflare-bots
title: "机器人攻击模式与超级机器人攻击模式"
description: "选择全域机器人检查或按类别设置操作与例外。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Bot Fight Mode", "Super Bot Fight Mode", "已验证机器人"]
sources:
  - title: "Cloudflare Docs · Bot Fight Mode"
    url: "https://developers.cloudflare.com/bots/get-started/bot-fight-mode/"
  - title: "Cloudflare Docs · Super Bot Fight Mode"
    url: "https://developers.cloudflare.com/bots/get-started/super-bot-fight-mode/"
---

# 机器人攻击模式与超级机器人攻击模式

**域 → 安全性 → 设置 → 机器人流量**

选择全域机器人检查或按类别设置操作与例外。

- Bot Fight Mode 对全域识别出的自动化流量发起计算质询。WAF 自定义规则的“跳过”无法为此模式排除路径。

- 在支持的套餐启用 Super Bot Fight Mode 前先关闭基本模式。点各流量类别的编辑图标设置操作。

- 分别检查确定自动化、套餐可用时的可能自动化，以及已验证机器人。阻止已验证爬虫可能影响搜索收录。

![基本模式 → 全域检查 → 不支持 WAF 跳过 / 超级模式 → 分类操作 → 支持指定范围跳过](./assets/diagram.svg)

- 将检查扩展到图片和脚本前查看静态资源保护。在“安全性 → 分析 → 事件”确认实际执行缓解的服务。

- 若可信集成受超级模式影响，在前面创建自定义跳过规则，限定主机、路径与可信来源。仅选择 Super Bot Fight Mode 组件。
