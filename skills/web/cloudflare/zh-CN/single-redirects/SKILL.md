---
name: cloudflare-single-redirects
title: "www 与根域规范重定向"
description: "切换主机名时保留路径、查询字符串和预期 HTTP 方法。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["单个重定向", "301", "308"]
sources:
  - title: "Cloudflare Docs · Create a redirect rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/url-forwarding/single-redirects/create-dashboard/"
  - title: "Cloudflare Docs · Single Redirects settings"
    url: "https://developers.cloudflare.com/rules/url-forwarding/single-redirects/settings/"
---

# www 与根域规范重定向

**域 → 规则 → 概述 → 创建规则 → 重定向规则**

切换主机名时保留路径、查询字符串和预期 HTTP 方法。

- 确保来源 DNS 记录已代理，HTTPS 有可用边缘证书。选“通配符模式”，输入 `http*://www.example.com/*` 或分别限定两种协议。

- 该模式有两个星号，目标填 `https://example.com/${2}`。第一组捕获可选的 `s`。若来源为 `https://www.example.com/*`，路径则为 `${1}`。

- 也可选“自定义筛选表达式” `http.host eq "www.example.com"`，动态目标填 `concat("https://example.com", http.request.uri.path)`。

![www · /a?ref=1 → 保留查询 → 根域 · /a?ref=1 / POST · /submit → 308 → POST · /submit](./assets/diagram.svg)

- 动态目标打开“保留查询字符串”传递 `?ref=1`。末尾通配符捕获已含查询。临时用 302，永久用 301。必须保留 POST 方法及正文时分别用 307 或 308。

- 根域转 www 时对调匹配主机和目标。只部署一个方向，源站或边缘的反向规则会造成循环。
