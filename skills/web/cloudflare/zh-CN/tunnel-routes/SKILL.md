---
name: cloudflare-tunnel-routes
title: "发布应用与隧道回源 TLS"
description: "将公共主机映射到本地服务并验证最后一段 TLS。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["隧道", "公共主机名", "No TLS Verify"]
sources:
  - title: "Cloudflare Docs · Create a tunnel (dashboard)"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/get-started/create-remote-tunnel/"
  - title: "Cloudflare Docs · Origin parameters"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/configure-tunnels/origin-parameters/"
---

# 发布应用与隧道回源 TLS

**网络 → 隧道 → 选择隧道 → 路由 → 添加路由 → 已发布的应用程序**

将公共主机映射到本地服务并验证最后一段 TLS。

- 受限应用应先创建匹配的 Access 应用，再发布路由。已发布的应用程序路由（原公共主机名）可能直接公开服务。

- 输入子域、域和所需路径限制。若服务与连接器同机，服务 URL 可填 `http://localhost:8080`。

- 其他主机使用连接器可达的地址，如 `https://10.0.0.8:8443`。容器内的 localhost 指该容器。保存并检查 DNS 冲突。

![app.example.com → Access → Cloudflare Tunnel → cloudflared → TLS · SNI → 10.0.0.8:8443](./assets/diagram.svg)

- 在“编辑路由 → 其他应用程序设置 → TLS”将源服务器名称设为服务证书中的名称。另用 HTTP Host 标头选择虚拟主机。

- “禁用 TLS 证书验证”（No TLS Verify）会关闭源站身份校验。优先配置信任 CA 和正确名称。诊断证书错误后恢复验证。
