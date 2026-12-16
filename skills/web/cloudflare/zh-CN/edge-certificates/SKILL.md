---
name: cloudflare-edge-certificates
title: "通用 SSL 覆盖范围与 TLS 版本"
description: "检查代理主机的证书覆盖范围及可协商的 TLS 版本。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["通用 SSL", "TLS", "边缘证书"]
sources:
  - title: "Cloudflare Docs · Universal SSL"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/"
  - title: "Cloudflare Docs · Minimum TLS Version"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/minimum-tls/"
---

# 通用 SSL 覆盖范围与 TLS 版本

**域 → SSL/TLS → 边缘证书**

检查代理主机的证书覆盖范围及可协商的 TLS 版本。

- 展开证书包，核对主机、颁发机构、到期日与状态。确认请求名称受覆盖且证书为“活动”后再强制 HTTPS。

- 完整 DNS 设置下，通用 SSL 通常覆盖 `example.com` 与 `*.example.com`。通配符能匹配 `shop.example.com`，无法匹配 `a.shop.example.com`。

- 多级子域可订购对应的高级证书，或在支持时使用 Total TLS。若验证待处理，查看域控制验证指引及 CAA 限制。

![shop.example.com → *.example.com → 已覆盖 / a.shop.example.com → *.example.com → 超出通配范围](./assets/diagram.svg)

- “最低 TLS 版本”约束访客端。调至 1.2 会排除只支持 1.0/1.1 的客户端。“TLS 1.3”允许较新客户端协商该版本。

- 仅 DNS 的主机展示服务器自己的证书。先查看浏览器中的证书主题及 SAN，再判断边缘设置是否适用。
