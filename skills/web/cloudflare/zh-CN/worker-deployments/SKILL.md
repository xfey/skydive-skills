---
name: cloudflare-worker-deployments
title: "Worker 部署与版本回退"
description: "区分已保存的 Worker 版本、线上流量及持久化数据。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Workers", "部署", "版本"]
sources:
  - title: "Cloudflare Docs · Dashboard"
    url: "https://developers.cloudflare.com/workers/get-started/dashboard/"
  - title: "Cloudflare Docs · Rollbacks"
    url: "https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/"
---

# Worker 部署与版本回退

**帐户 → Workers 和 Pages → 创建应用程序**

区分已保存的 Worker 版本、线上流量及持久化数据。

- 选择 Hello World 等起始模板或连接仓库进行 Worker 构建。设置唯一 Worker 名称并部署。

- 打开 Worker 概述，访问已启用的 `workers.dev` 地址。支持时可点“编辑代码”打开网页编辑器。部署前预览请求。

- 版本包含代码和受版本管理的配置。“部署”显示实际接收流量的版本。渐进发布时检查流量比例。

![版本 A → 90% → 分流 / 回退至 A → 100% → 存储不回退](./assets/diagram.svg)

- 在已知可用版本行选“部署 → ⋯ → 回退”。回退会结束分流，让选中版本承接全部流量。

- KV 条目、R2 对象和 D1 行仍保持当前状态。核对绑定可用性及架构兼容性。后续 Git 构建可能再次覆盖回退版本。
