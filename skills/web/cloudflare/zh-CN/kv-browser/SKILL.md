---
name: cloudflare-kv-browser
title: "KV 命名空间与键值浏览"
description: "浏览已存储值、编辑键并判断跨区域可见性延迟。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Workers KV", "命名空间", "KV Pairs"]
sources:
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/kv/get-started/"
  - title: "Cloudflare Docs · How KV works"
    url: "https://developers.cloudflare.com/kv/concepts/how-kv-works/"
---

# KV 命名空间与键值浏览

**帐户 → 存储和数据库 → Workers KV → 命名空间 → KV 对**

浏览已存储值、编辑键并判断跨区域可见性延迟。

- 选择创建实例并命名命名空间，或打开现有空间。修改前将其 ID 与调用方 Worker 的绑定核对。

- 打开 KV 对，查找区分大小写的完整键。可约定用 `config:` 前缀组织名称。斜杠也是键的一部分。

- 输入键和值，再点添加条目。已有值使用行内编辑。保持应用期望的格式，尤其是 JSON 文本的引号和大括号。

![KV 对 → config:lang → 新值 / 远端读取 → 缓存值 → TTL 后刷新](./assets/diagram.svg)

- 更新会替换整个值。由于缓存 TTL，面板读数与远端 Worker 可能有 60 秒或更久的差异。未找到的查询结果也会缓存。

- 重写前确认命名空间和键。并发修改可能相互覆盖，要求原子递增的计数器不适合用 KV。
