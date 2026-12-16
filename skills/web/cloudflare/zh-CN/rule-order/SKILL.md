---
name: cloudflare-rule-order
title: "规则阶段与页面规则迁移"
description: "按动作拆分旧页面规则，判断后续条件是否仍有机会执行。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则集", "页面规则", "执行顺序"]
sources:
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
  - title: "Cloudflare Docs · Page Rules migration guide"
    url: "https://developers.cloudflare.com/rules/reference/page-rules-migration/"
---

# 规则阶段与页面规则迁移

**域 → 规则 → 概述 → 创建规则**

按动作拆分旧页面规则，判断后续条件是否仍有机会执行。

- 将“转发 URL”迁到重定向规则，缓存级别迁到缓存规则，分路径 SSL 或 Rocket Loader 迁到配置规则。将各 URL 模式改写为筛选条件。

- 单个重定向先于 URL 规范化和重写。命中重定向即结束处理，浏览器访问目标时发起新请求。

- 重写先于配置和源站规则。后续 WAF 自定义规则、速率限制、托管规则能看到重写后的路径。需要原路径时，在支持处使用 `raw.http.request.uri.path`。

![单个重定向 → URL 重写 → 配置与回源 → WAF → 批量重定向 → 请求头与缓存](./assets/diagram.svg)

- 批量重定向在上述安全阶段之后。请求头转换先于缓存规则，响应头在返回时修改。

- 排序只影响本阶段。同阶段筛选器读取相同输入。非终止操作重复写同一设置时通常以后者为准。停用旧规则前用规则模拟器（原 Trace）检查代表性 URL。
