---
name: cloudflare-tunnel-connectors
title: "面板托管的隧道与连接器令牌"
description: "连接 cloudflared 与 Cloudflare，区分连接器健康状态和服务可达性。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Cloudflare Tunnel", "cloudflared", "连接器"]
sources:
  - title: "Cloudflare Docs · Create a tunnel (dashboard)"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/get-started/create-remote-tunnel/"
  - title: "Cloudflare Docs · Tunnel tokens"
    url: "https://developers.cloudflare.com/tunnel/reference/tunnel-tokens/"
---

# 面板托管的隧道与连接器令牌

**帐户 → 网络 → 隧道 → 创建隧道**

连接 cloudflared 与 Cloudflare，区分连接器健康状态和服务可达性。

- 旧版 Zero Trust 入口为“网络 → 连接器 → Cloudflare 隧道”。按提示选择 Cloudflared，命名并创建隧道。

- 选择连接器主机的系统和架构。复制生成的安装命令，在能访问服务的机器运行。命令通过隧道令牌安装或注册连接器。

- 妥善保管命令。持有令牌者可为此隧道运行连接器。cloudflared 主动建立出站连接，应用无需开放公网入站端口。

![cloudflared → 出站隧道 → 正常 / cloudflared → 本地端口未监听 → 502](./assets/diagram.svg)

- 等待连接后继续。“正常”表示连接器已连上 Cloudflare。出现 502 仍可能是本地监听不可达或协议错误。

- 在“概述 → 隧道令牌”管理凭据。冗余副本应有等效回源权限。轮换后逐台更新安装配置再重启连接器。
