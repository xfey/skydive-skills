---
name: cloudflare-pages-previews
title: "预览分支与生产回退"
description: "筛选预览分支、保护预览地址并恢复生产部署。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Pages", "预览部署", "回退"]
sources:
  - title: "Cloudflare Docs · Branch deployment controls"
    url: "https://developers.cloudflare.com/pages/configuration/branch-build-controls/"
  - title: "Cloudflare Docs · Preview deployments"
    url: "https://developers.cloudflare.com/pages/configuration/preview-deployments/"
  - title: "Cloudflare Docs · Rollbacks"
    url: "https://developers.cloudflare.com/pages/configuration/rollbacks/"
---

# 预览分支与生产回退

**Workers 和 Pages → Pages 项目 → 设置 → 构建 → 分支控制**

筛选预览分支、保护预览地址并恢复生产部署。

- 指定生产分支及推送时是否自动构建生产版本。预览部署可选全部、无或自定义分支。

- 自定义分支先排除再包含。包含 `feature/*` 并排除 `feature/draft*` 可跳过草稿。未匹配的分支也会跳过。

- 在“部署”打开预览。哈希地址对应本次构建，规范化的分支别名则跟随该分支最新成功预览。

![feature/ui → 预览构建 → 分支别名 / main → 生产构建 → 自定义域](./assets/diagram.svg)

- 预览默认公开。在“设置 → 常规 → 启用访问策略”保护预览。生产域名访问权限需单独检查。

- 在“部署 → 所有部署”选择成功的生产构建 → “⋯ → 回退到此部署”。这会切换线上版本，Git 保持原状。预览构建不可作为回退目标。
