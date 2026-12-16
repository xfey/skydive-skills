---
name: cloudflare-compression
title: "Brotli 与压缩算法协商"
description: "按内容类型设置响应压缩并检查实际协商出的编码。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Brotli", "Gzip", "Zstandard"]
sources:
  - title: "Cloudflare Docs · Create a compression rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/compression-rules/create-dashboard/"
  - title: "Cloudflare Docs · Compression Rules settings"
    url: "https://developers.cloudflare.com/rules/compression-rules/settings/"
---

# Brotli 与压缩算法协商

**域 → 规则 → 概述 → 创建规则 → 压缩规则**

按内容类型设置响应压缩并检查实际协商出的编码。

- 使用已代理主机。先选默认内容类型，或用自定义表达式限定响应范围。

- 在压缩选项中，自动模式由 Cloudflare 决定支持算法的顺序。默认模式使用常规内容类型策略。

- 自定义优先级时可把 Brotli 放在 Gzip 之前。浏览器用 `Accept-Encoding` 声明 `br`、`gzip` 或 `zstd`。不能强制使用客户端不支持的编码。

![br, gzip → Brotli 优先 → Content-Encoding: br / 仅 gzip → 回退 Gzip → gzip](./assets/diagram.svg)

- 部署后在 HTTPS 文本资源的“网络 → 标头”检查 `Content-Encoding`。比较传输与解码大小。小文件或已压缩文件收益可能有限。

- 未生效时检查源站 `Cache-Control: no-transform`。传输压缩与源文件精简、缓存新鲜度彼此独立。
