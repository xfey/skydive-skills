---
name: cloudflare-purge-cache
title: "按范围清除缓存与清除所有内容"
description: "选择最小清除范围，覆盖过期的边缘对象及 URL 变体。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["清除缓存", "Cache-Tag", "前缀"]
sources:
  - title: "Cloudflare Docs · Purge cache"
    url: "https://developers.cloudflare.com/cache/how-to/purge-cache/"
  - title: "Cloudflare Docs · Purge cache key resources"
    url: "https://developers.cloudflare.com/cache/how-to/purge-cache/purge-cache-key/"
---

# 按范围清除缓存与清除所有内容

**域 → 缓存 → 配置 → 清除缓存 → 自定义清除**

选择最小清除范围，覆盖过期的边缘对象及 URL 变体。

- 单个文件选 URL。粘贴完整地址，包含协议、主机、区分大小写的路径和参与缓存键的查询参数。

- 前缀填 `example.com/assets/`，省略协议与通配符。保留末尾斜杠，避免误匹配 `assets-old` 等名称。

- 主机名清除指定主机。标记匹配源站预先在 `Cache-Tag` 写入的值。DNS 记录标签与响应缓存无关。

![URL → /assets/a.css → 单个对象 / 前缀 → example.com/assets/ → 整个目录树](./assets/diagram.svg)

- 缓存键含请求头时，单纯清除 URL 可能漏掉变体。可按标记、前缀或主机清除。“清除所有内容”影响整个域，可能令回源量突增。

- 确认清除后发起新的 GET，查看 `CF-Cache-Status`。浏览器和 Service Worker 缓存仍可能提供旧副本。
