---
name: cloudflare-origin-ca
title: "签发与安装 Origin CA 源站证书"
description: "配对源站证书和私钥，供 Cloudflare 验证 HTTPS 回源。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Origin CA", "PEM", "完全（严格）"]
sources:
  - title: "Cloudflare Docs · Cloudflare origin CA"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/"
  - title: "Cloudflare Docs · Encryption modes"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/"
---

# 签发与安装 Origin CA 源站证书

**域 → SSL/TLS → 源服务器 → 源证书 → 创建证书**

配对源站证书和私钥，供 Cloudflare 验证 HTTPS 回源。

- 选择由 Cloudflare 生成 RSA 或 ECC 密钥，或粘贴主机面板生成的 CSR。使用 CSR 时私钥留在原服务器。

- 在 SAN 中列出回源名称，根域需与 `*.example.com` 分开填写。设置证书有效期并创建。

- 按主机要求选择 PEM 等密钥格式。关闭前分别保存已签发证书及生成的私钥，私钥只显示一次。

![浏览器 → 公共边缘证书 → Cloudflare / Cloudflare → Origin CA + SAN → 源站 :443](./assets/diagram.svg)

- 在主机面板将证书和私钥安装到对应虚拟主机的 443 端口。按需补充 Origin CA 根证书。在“SSL/TLS → 概述”选“完全（严格）”。

- 浏览器直连通常不信任 Origin CA。保持代理，或在切换仅 DNS 前安装公共可信证书。到期前安排更换。
