---
name: cloudflare-encryption-modes
title: "两段连接的 SSL/TLS 加密模式"
description: "选择代理流量回源协议及源站证书验证方式。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["SSL/TLS", "灵活", "完全（严格）"]
sources:
  - title: "Cloudflare Docs · Encryption modes"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/"
  - title: "Cloudflare Docs · ERR_TOO_MANY_REDIRECTS"
    url: "https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/"
---

# 两段连接的 SSL/TLS 加密模式

**域 → SSL/TLS → 概述 → 配置**

选择代理流量回源协议及源站证书验证方式。

- 自动 SSL/TLS 会在符合条件的主机上测试升级。选“自定义 SSL/TLS”可指定加密模式并保存。

- “关闭”使用 HTTP，访客没有 HTTPS 保护。“灵活”在 Cloudflare 终止常规 HTTPS 连接，回源用 HTTP。

- 若源站把所有 HTTP 请求重定向至 HTTPS，灵活模式会循环跳转。安装有效源站证书，再切换到“完全（严格）”。

![灵活 · HTTPS → 边缘 TLS → HTTP 回源 / 完全（严格）· HTTPS → 边缘 TLS → 验证回源证书](./assets/diagram.svg)

- “完全”沿用访客协议。HTTPS 回源加密但不验证证书。“完全（严格）”还检查有效期、可信颁发机构和主机名。

- 严格验证可用公共 CA 或 Cloudflare Origin CA。HTTPS 可用后，启用“边缘证书 → 始终使用 HTTPS”让 HTTP 访客也升级。
