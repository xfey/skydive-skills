---
name: cloudflare-tiered-cache
title: "分层缓存与 Cache Reserve 准入条件"
description: "汇聚边缘未命中请求，延长合格对象在边缘被淘汰后的保留时间。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["分层缓存", "Smart Tiered Cache", "Cache Reserve"]
sources:
  - title: "Cloudflare Docs · Tiered Cache"
    url: "https://developers.cloudflare.com/cache/how-to/tiered-cache/"
  - title: "Cloudflare Docs · Cache Reserve"
    url: "https://developers.cloudflare.com/cache/advanced-configuration/cache-reserve/"
---

# 分层缓存与 Cache Reserve 准入条件

**域 → 缓存 → 分层缓存或 Cache Reserve**

汇聚边缘未命中请求，延长合格对象在边缘被淘汰后的保留时间。

- 启用分层缓存，可用时选择智能分层缓存。下层节点未命中时先询问上层，再按需回源。

- 智能拓扑选择靠近源站的上层节点。源站使用任播时，检查源站配置及可用的区域提示。

- 在 Cache Reserve 启用前查看计费。持久存储可承接上层未命中请求，存储和操作分别收费。

![边缘未命中 → 上层缓存 → 持久层未命中 → 回源获取 → 存入合格对象 → 边缘返回](./assets/diagram.svg)

- 准入要求内容可缓存、新鲜度 TTL 至少十小时且有 `Content-Length`。图片转换可保留原图，缩放变体不会进入 Reserve。

- 新鲜度决定重新验证时间。保留期初始为 30 天，访问会续期。按 URL 清除会直接删除存储内容，更大范围的失效操作可能暂时保留计费存储。
