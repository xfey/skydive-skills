---
name: cloudflare-worker-routing
title: "Worker 路由与自定义域"
description: "拦截现有源站的指定路径，或直接以 Worker 作为源站。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Workers", "路由", "自定义域"]
sources:
  - title: "Cloudflare Docs · Routes"
    url: "https://developers.cloudflare.com/workers/configuration/routing/routes/"
  - title: "Cloudflare Docs · Custom Domains"
    url: "https://developers.cloudflare.com/workers/configuration/routing/custom-domains/"
---

# Worker 路由与自定义域

**Workers 和 Pages → Worker → 设置 → 域和路由 → 添加**

拦截现有源站的指定路径，或直接以 Worker 作为源站。

- 现有域已有代理 DNS 记录时选“路由”。选择域并填 `example.com/api/*` 等模式，仅拦截匹配请求。

- 省略协议可覆盖 HTTP 和 HTTPS。路径区分大小写。末尾星号覆盖子路径及查询字符串。必要时另匹配裸路径 `/api`。

- 最具体的匹配路由优先。依赖路由实施访问检查前，核对重叠模式和故障处理方式。

![example.com/api/* → 路由 → Worker → 源站 / api.example.com → 自定义域 → Worker 即源站](./assets/diagram.svg)

- 若整个主机由 Worker 提供服务，选“自定义域”并填准确主机名，如 `api.example.com`。Cloudflare 配置 DNS 和证书。先处理已有 CNAME 冲突。

- 自定义域覆盖该主机所有路径。另行检查 `workers.dev` 端点，无需额外公开入口时将其关闭。
