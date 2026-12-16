---
name: cloudflare-hsts
title: "HSTS 有效期、子域与预加载"
description: "分阶段启用浏览器强制 HTTPS，避免回退时子域无法访问。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["HSTS", "预加载", "max-age"]
sources:
  - title: "Cloudflare Docs · HTTP Strict Transport Security (HSTS)"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/http-strict-transport-security/"
---

# HSTS 有效期、子域与预加载

**域 → SSL/TLS → 边缘证书 → HTTP 严格传输安全 (HSTS)**

分阶段启用浏览器强制 HTTPS，避免回退时子域无法访问。

- 检查 HTTPS 和续签后，点“启用 HSTS → 我了解 → 下一步”。先选择可用的较短非零最大有效期。

- 浏览器从有效 HTTPS 响应记住 `Strict-Transport-Security`，后续在本地升级请求，遇到证书错误拒绝访问。每次有效响应头都会刷新计时。

- “包括子域”会覆盖仅 DNS 和已委派的下级主机，需分别检查。“禁止嗅探”单独控制 MIME 类型探测。

![HTTPS + max-age → 浏览器记忆 → 本地升级 / max-age=0 → 再次访问的客户端 → 清除动态策略](./assets/diagram.svg)

- “预加载”添加指令。浏览器名单需另行提交，通常要求至少一年有效期、HTTPS 跳转及覆盖子域。移除需等待浏览器版本更新。

- 撤销动态 HSTS 时保存“0（禁用）”，并在原有效期内保持 HTTPS 有效。离线客户端仍保留缓存策略，预加载另行申请移除。
