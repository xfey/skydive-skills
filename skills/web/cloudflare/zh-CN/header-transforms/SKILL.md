---
name: cloudflare-header-transforms
title: "请求头与响应头转换"
description: "根据缓存处理顺序选择修改、移除或追加标头的位置。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["转换规则", "请求标头", "响应标头"]
sources:
  - title: "Cloudflare Docs · Create a request header transform rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/transform/request-header-modification/create-dashboard/"
  - title: "Cloudflare Docs · Create a response header transform rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/transform/response-header-modification/create-dashboard/"
---

# 请求头与响应头转换

**域 → 规则 → 概述 → 创建规则 → 请求标头转换规则或响应标头转换规则**

根据缓存处理顺序选择修改、移除或追加标头的位置。

- 先限定范围，如 `starts_with(http.request.uri.path, "/assets/")`。“修改请求标头”影响实际回源时服务器收到的内容。

- 静态设置写入字面值。动态设置可用 `ip.src.country` 为 `X-Visitor-Country` 赋值。“移除”清除指定字段。

- 浏览器接收的字段如 `X-Content-Type-Options: nosniff` 用“修改响应标头”。设置会替换已有值，添加则保留原值，多条 Set-Cookie 时尤其重要。

![传入请求 → 写入国家代码 → 源站 / 缓存响应 → 写入 nosniff → 浏览器](./assets/diagram.svg)

- 受保护字段有修改限制。回源 Host 用源站规则修改。响应 Cache-Control 的改写发生在边缘缓存判断之后。

- 部署后在浏览器网络面板检查响应头。新增回源请求头需查看源站日志，浏览器只显示本地发出的字段。
