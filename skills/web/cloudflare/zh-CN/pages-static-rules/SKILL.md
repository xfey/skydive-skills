---
name: cloudflare-pages-static-rules
title: "Pages 静态重定向与标头"
description: "检查构建产物中决定重定向、内部重写与响应头的文件。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Pages", "_redirects", "_headers"]
sources:
  - title: "Cloudflare Docs · Redirects"
    url: "https://developers.cloudflare.com/pages/configuration/redirects/"
  - title: "Cloudflare Docs · Headers"
    url: "https://developers.cloudflare.com/pages/configuration/headers/"
---

# Pages 静态重定向与标头

**Workers 和 Pages → Pages 项目 → 部署 → 部署详情**

检查构建产物中决定重定向、内部重写与响应头的文件。

- 在关联仓库的网页编辑器，将无扩展名的 `_redirects` 和 `_headers` 放入会复制到发布根目录的目录，通常是 `public/`。两者随构建发布。

- 在 `_redirects` 写一行 `/old/* /new/:splat 301` 保留剩余路径。精确路径放在通配规则前。临时跳转用 302。

- 同站规则 `/help /guide.html 200` 在内部提供目标文件并保留可见路径。重定向先于标头规则处理。

![/old/a → _redirects · 301 → /new/a / /assets/a.js → _headers → nosniff](./assets/diagram.svg)

- 在 `_headers` 让 `/assets/*` 独占一行，下一行缩进填写 `X-Content-Type-Options: nosniff`。其他标头继续缩进另起行。

- 在预览的网络面板查看 Location 和标头。由 Pages Functions 处理的路径需在函数中配置或从函数路由排除。
