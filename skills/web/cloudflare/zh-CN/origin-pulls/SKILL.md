---
name: cloudflare-origin-pulls
title: "经过身份验证的源服务器拉取与信任方向"
description: "要求 Cloudflare 在回源连接上出示客户端证书。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Authenticated Origin Pulls", "AOP", "mTLS"]
sources:
  - title: "Cloudflare Docs · Global"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/global/"
  - title: "Cloudflare Docs · Cloudflare origin CA"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/"
---

# 经过身份验证的源服务器拉取与信任方向

**域 → SSL/TLS → 源服务器 → 经过身份验证的源服务器拉取**

要求 Cloudflare 在回源连接上出示客户端证书。

- 使用“完全”或更强模式，优先“完全（严格）”。严格模式由 Cloudflare 验证服务器，AOP 则由源站验证客户端。

- 选全局模式时，从设置文档下载 Cloudflare AOP CA，导入源站的受信任客户端 CA。保留原服务器证书及私钥。

- 先将源站设为请求客户端证书但允许缺省。打开“全局”，在源站 TLS 日志确认各主机的客户端验证成功。

![源站 → 服务器证书 → 边缘验证 / Cloudflare → AOP 客户端证书 → 源站验证](./assets/diagram.svg)

- 随后在源站强制要求已验证客户端证书。无凭据的直连将失败。回退时先放宽源站要求，再关闭 AOP。

- 全局凭据由 Cloudflare 网络共享。若需区分区域或主机，评估专用客户端证书及对应信任范围。
