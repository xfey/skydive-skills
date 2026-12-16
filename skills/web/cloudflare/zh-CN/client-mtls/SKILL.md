---
name: cloudflare-client-mtls
title: "客户端证书签发与 mTLS 强制验证"
description: "为指定主机启用双向 TLS，用 WAF 规则拒绝未验证客户端。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["mTLS", "客户端证书", "WAF"]
sources:
  - title: "Cloudflare Docs · Create a client certificate"
    url: "https://developers.cloudflare.com/ssl/client-certificates/create-a-client-certificate/"
  - title: "Cloudflare Docs · Enable mTLS"
    url: "https://developers.cloudflare.com/ssl/client-certificates/enable-mtls/"
---

# 客户端证书签发与 mTLS 强制验证

**域 → SSL/TLS → 客户端证书**

为指定主机启用双向 TLS，用 WAF 规则拒绝未验证客户端。

- 点“添加证书”（Add Certificate），选择由 Cloudflare 生成密钥对或提交 CSR。设置证书有效期并继续。在当前页面保存证书及生成的私钥。

- 将证书与密钥安装到客户端证书库。需单独撤销的设备分别签发。

- 在“主机 → 编辑”添加已代理名称，如 `api.example.com`，然后保存。TLS 协商时会请求客户端凭据。

![客户端证书 → 验证通过 → 继续处理 / 无客户端证书 → 主机匹配且未验证 → WAF 阻止](./assets/diagram.svg)

- 选“创建 mTLS 规则”。将“阻止”的否定判断限定至该主机，如 `http.host eq "api.example.com" and not cf.tls_client_auth.cert_verified`。

- 如需拦截已撤销凭据，在拒绝条件中加入 `cf.tls_client_auth.cert_revoked`。在安全性事件对比携带与未携带证书的请求。
