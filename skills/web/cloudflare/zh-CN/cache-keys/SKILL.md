---
name: cloudflare-cache-keys
title: "自定义缓存键与变体隔离"
description: "复用相同响应，同时区分语言或版本差异。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["缓存键", "查询字符串", "Cookies"]
sources:
  - title: "Cloudflare Docs · Available settings"
    url: "https://developers.cloudflare.com/cache/how-to/cache-rules/settings/"
  - title: "Cloudflare Docs · Cache keys"
    url: "https://developers.cloudflare.com/cache/how-to/cache-keys/"
---

# 自定义缓存键与变体隔离

**域 → 缓存 → 缓存规则 → 创建规则 → 符合缓存条件 → 缓存键**

复用相同响应，同时区分语言或版本差异。

- 先限定公开路径。缓存键决定哪些请求共用缓存对象。对比两个完整 URL，判断哪些差异确实影响响应。

- 点“添加设置 → 缓存键”。选项随套餐变化，高级查询参数、标头、Cookie 和用户字段通常需企业版。

- 只有源站忽略 `utm_source` 等跟踪参数时才可排除。保留语言 `lang` 和资源版本 `v` 等选择参数。

![?lang=en&utm=x → 排除 utm → 键 · lang=en / ?lang=zh&utm=x → 排除 utm → 键 · lang=zh](./assets/diagram.svg)

- 查询字符串排序可合并参数顺序不同的请求。重复键顺序有意义时避免排序。纳入完整 Cookie 或取值过多的标头会使缓存碎片化。

- 身份相关响应应绕过缓存。公开多语言内容每种请求两次，比较正文语言与 `Age`。修改缓存键后按对应范围清除旧变体。
