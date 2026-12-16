---
name: cloudflare-private-routes
title: "隧道私有路由与拆分隧道"
description: "让已注册设备访问私网，无需发布公共应用。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Zero Trust", "CIDR", "Cloudflare One Client"]
sources:
  - title: "Cloudflare Docs · Create a tunnel (dashboard)"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/get-started/create-remote-tunnel/"
  - title: "Cloudflare Docs · Split Tunnels"
    url: "https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/configure/route-traffic/split-tunnels/"
---

# 隧道私有路由与拆分隧道

**帐户 → 网络 → 路由 → 创建路由 → 隧道 CIDR**

让已注册设备访问私网，无需发布公共应用。

- 选择 cloudflared 所在主机能访问目标的已连接隧道。在网络中填 `10.0.0.8/32` 等主机路由或所需最小子网。

- 可用时选择适当的虚拟网络并创建路由。地址范围重叠时用不同虚拟网络隔离。

- 打开“Zero Trust → 团队和资源 → 设备 → 设备配置文件 → 常规配置文件 → 配置”，选择设备的 Cloudflare One Client 配置。选择承载设备流量的模式，仅 DNS 模式无法转发应用数据包。

![已注册设备 → 拆分隧道 → Gateway → 10.0.0.8/32 → cloudflared → 私有服务](./assets/diagram.svg)

- 在拆分隧道的包含模式加入目标 CIDR。排除模式检查 `10.0.0.0/8` 等较宽排除项，缩小范围并保留其他本地排除项。

- 先测试私有 IP，再测试私有主机名。若 IP 可达，检查内部 DNS 解析。用 Gateway 网络策略限定身份及端口。
