---
name: cloudflare-redirect-loops
title: "ERR_TOO_MANY_REDIRECTS 与策略冲突"
description: "沿重定向链定位反复切换的协议或主机名。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["ERR_TOO_MANY_REDIRECTS", "灵活", "Location"]
sources:
  - title: "Cloudflare Docs · ERR_TOO_MANY_REDIRECTS"
    url: "https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/"
  - title: "Cloudflare Docs · HTTP Strict Transport Security (HSTS)"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/http-strict-transport-security/"
---

# ERR_TOO_MANY_REDIRECTS 与策略冲突

**域 → SSL/TLS → 概述** · **域 → 规则 → 概述**

沿重定向链定位反复切换的协议或主机名。

- 在浏览器网络面板打开保留日志并停用缓存。重新加载，逐条比对 301、302、307 或 308 及其 `Location` 标头。

- 重复出现完全相同的 HTTPS URL 常见于灵活模式与源站强制 HTTPS 并存。Cloudflare 每次用 HTTP 回源，又收到相同跳转。

- 安装有效源站证书后选择完全（严格）。确认应用通过可信代理的 `X-Forwarded-Proto` 等标头识别原始协议。

![HTTPS → 灵活 → HTTP → 301 → 原 HTTPS / HTTPS → 严格 → HTTPS → 200](./assets/diagram.svg)

- HTTP 与 HTTPS 交替常因源站降级和始终使用 HTTPS 或浏览器 HSTS 冲突。移除降级规则。浏览器内部升级可能没有服务器响应。

- www 与根域交替时检查单个、批量、旧页面规则及应用跳转。保留一个规范目标，用新浏览器配置排除已缓存的永久重定向。
