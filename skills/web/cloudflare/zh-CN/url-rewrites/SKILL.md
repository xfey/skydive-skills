---
name: cloudflare-url-rewrites
title: "URL 路径重写与查询替换"
description: "在内部改写传入 URL，保持浏览器地址不变。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["转换规则", "URL 重写", "路径"]
sources:
  - title: "Cloudflare Docs · Create a URL rewrite rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/transform/url-rewrite/create-dashboard/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# URL 路径重写与查询替换

**域 → 规则 → 概述 → 创建规则 → URL 重写规则**

在内部改写传入 URL，保持浏览器地址不变。

- 选择“通配符模式”。在路径的目标路径填 `/old/*`，重写为 `/new/${1}`。捕获组按星号出现顺序编号。

- 自定义筛选可组合主机名与 `starts_with(http.request.uri.path, "/old/")`。固定目标选静态，表达式选动态。

- 单独设置查询部分。保留可透传参数，或重写为 `view=compact` 等值，无需开头的问号。

![/old/a?p=1 → 保留查询 → /new/a?p=1 / /old/a?p=1 → 替换查询 → /new/a?view=compact](./assets/diagram.svg)

- 重写只改变内部 URI，不发出 3xx。回源主机或端口用源站规则，浏览器可见的地址变更用重定向规则。

- 后续 WAF 和缓存条件能看到 `/new/`。同一阶段的重写按阶段输入判断，第二条只匹配第一条结果会漏掉请求。
