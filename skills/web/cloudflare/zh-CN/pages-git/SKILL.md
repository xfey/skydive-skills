---
name: cloudflare-pages-git
title: "Pages Git 集成与构建输出"
description: "关联仓库并对齐构建根目录、命令与发布目录。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Pages", "Git", "构建设置"]
sources:
  - title: "Cloudflare Docs · Git integration"
    url: "https://developers.cloudflare.com/pages/get-started/git-integration/"
  - title: "Cloudflare Docs · Build configuration"
    url: "https://developers.cloudflare.com/pages/configuration/build-configuration/"
---

# Pages Git 集成与构建输出

**帐户 → Workers 和 Pages → 创建应用程序 → 继续使用 Pages**

关联仓库并对齐构建根目录、命令与发布目录。

- 在 Pages 流程选“导入现有 Git 仓库”。为目标仓库授权 GitHub 或 GitLab，选中仓库并开始设置。

- 设置项目名以确定 `<project>.pages.dev`，再选生产分支。其他分支沿用预览设置。Git 项目无法直接切换到直接上传模式。

- 选择框架预设并核对根目录。多项目仓库中指定含依赖清单的应用目录，如 `apps/web`。

![Git 仓库 → apps/web → npm run build → dist/ → index.html → pages.dev](./assets/diagram.svg)

- 让构建命令（如 `npm run build`）与相对根目录的构建输出目录（如 `dist`）对应。已构建的静态站可留空构建命令。

- 保存并部署，在“部署”打开构建日志。若构建成功但首页 404，检查发布目录是否缺少 `index.html`。
