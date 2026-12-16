---
name: cloudflare-cache-rules
title: "缓存资格与 TTL 覆盖"
description: "限定公共缓存范围，排除个性化响应并设置有效期。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["缓存规则", "边缘 TTL", "绕过"]
sources:
  - title: "Cloudflare Docs · Create a rule in the dashboard"
    url: "https://developers.cloudflare.com/cache/how-to/cache-rules/create-dashboard/"
  - title: "Cloudflare Docs · Available settings"
    url: "https://developers.cloudflare.com/cache/how-to/cache-rules/settings/"
---

# 缓存资格与 TTL 覆盖

**域 → 缓存 → 缓存规则 → 创建规则**

限定公共缓存范围，排除个性化响应并设置有效期。

- 使用自定义筛选，如 `http.host eq "example.com" and starts_with(http.request.uri.path, "/static/")`。“符合缓存条件”让 HTML 等通常动态的类型也可参与缓存。

- 登录、帐户、购物车及依赖会话的请求选“绕过缓存”。将具体排除规则放在范围重叠的宽泛资格规则之后，使排除生效。

- 在“边缘 TTL”选择遵循源站 Cache-Control、缺省回退方式或固定时长覆盖。强制缓存私有内容可能将用户数据发给其他人。

![/static/a.css → 符合条件 → MISS → HIT / /account/ → 绕过缓存 → 源站响应](./assets/diagram.svg)

- 可用时按状态码设置较短的错误缓存时间。“浏览器 TTL”独立控制下游有效期。清除边缘缓存后浏览器本地副本仍可能有效。

- 部署后在浏览器网络面板比较重复 GET 的响应。`CF-Cache-Status: MISS` 后变成 `HIT` 表明复用。符合资格并不保证命中。
