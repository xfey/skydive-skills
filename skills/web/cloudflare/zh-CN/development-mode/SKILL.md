---
name: cloudflare-development-mode
title: "开发模式与静态资源旧版本排查"
description: "区分临时绕过边缘缓存、缓存失效与浏览器缓存。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["开发模式", "绕过缓存", "Polish"]
sources:
  - title: "Cloudflare Docs · Development Mode"
    url: "https://developers.cloudflare.com/cache/reference/development-mode/"
  - title: "Cloudflare Docs · Purge cache"
    url: "https://developers.cloudflare.com/cache/how-to/purge-cache/"
---

# 开发模式与静态资源旧版本排查

**域 → 缓存 → 配置 → 开发模式**

区分临时绕过边缘缓存、缓存失效与浏览器缓存。

- 打开开发模式可在整个域对照测试。Cloudflare 暂时绕过边缘缓存和 Polish，网页代理继续工作。

- 三小时后自动结束，也可手动关闭。已缓存文件仍在，期间回源请求会增加。

- 打开浏览器开发者工具 → 网络 → 停用缓存，保持面板打开。重新加载相同 URL，检查 Service Worker 是否接管，并比对正文。

![开启模式 → 绕过 3 小时 → 源站副本 / 模式到期 → 恢复缓存 → 旧副本可能复用](./assets/diagram.svg)

- 若仍是旧内容，检查源站部署、应用缓存和上游 CDN。若绕过后恢复正常，在恢复缓存前清除受影响 URL。

- 单一路径需长期例外时，使用“缓存规则 → 绕过缓存”。关闭开发模式后复查后续 GET。
