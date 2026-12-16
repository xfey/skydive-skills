---
name: cloudflare-cache-defaults
title: "缓存级别与浏览器缓存 TTL"
description: "分别设置查询参数变体及访客复用响应的时长。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["浏览器缓存 TTL", "缓存级别", "查询字符串"]
sources:
  - title: "Cloudflare Docs · Caching levels"
    url: "https://developers.cloudflare.com/cache/how-to/set-caching-levels/"
  - title: "Cloudflare Docs · Set Browser Cache TTL"
    url: "https://developers.cloudflare.com/cache/how-to/edge-browser-cache-ttl/set-browser-ttl/"
---

# 缓存级别与浏览器缓存 TTL

**域 → 缓存 → 配置**

分别设置查询参数变体及访客复用响应的时长。

- 缓存级别选“标准”时，`app.css?v=1` 与 `app.css?v=2` 分别缓存，适合通过参数区分版本。

- “忽略查询字符串”让合格静态扩展名共用对象，修改版本参数后仍可能返回旧文件。“无查询字符串”只缓存不带参数的 URL。

- 浏览器缓存 TTL 选“遵循现有标头”可保留源站新鲜度策略。固定域 TTL 可能把更短的源站时限提高到该下限。

![标准 → ?v=1 ≠ ?v=2 → 两个 CSS 对象 / 忽略查询 → ?v=1 = ?v=2 → 共用 CSS](./assets/diagram.svg)

- 分路径设置使用“缓存规则 → 浏览器 TTL”。边缘 TTL 单独决定 Cloudflare 的复用时间。在网络面板检查 `Cache-Control` 与 `Expires`。

- 浏览器缓存时间较长时使用含内容指纹的文件名。清除边缘缓存无法召回仍有效的本地文件，更换文件名才能可靠触发更新。
