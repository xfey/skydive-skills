---
name: github-web-pages-source
title: "Pages 发布源与部署记录"
description: "选择分支目录或自定义 Actions 构建，定位部署失败的环节。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Pages", "Deploy from a branch", "GitHub Actions"]
sources:
  - title: "GitHub Docs · 为您的 GitHub Pages 网站配置发布源"
    url: "https://docs.github.com/zh/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site"
  - title: "GitHub Docs · 创建GitHub Pages网站"
    url: "https://docs.github.com/zh/pages/getting-started-with-github-pages/creating-a-github-pages-site"
---

# Pages 发布源与部署记录

1. 打开存储库 **Settings → Pages → Build and deployment → Source**。静态文件或标准 Jekyll 构建选 **Deploy from a branch**。

2. 在 **Branch** 选已有分支及 `/(root)` 或 `/docs`，点 **Save**。入口文件应在所选目录顶层。

3. 在发布源中查找 `index.html`、`index.md` 或 `README.md`。删除已选的 `/docs` 目录会导致构建失败。

![分支 · / (root) → 网站位于库根目录 · 分支 · /docs → 网站位于文档目录 · GitHub Actions → 工作流构件](./assets/pages-source.svg)

4. 自定义生成器选 **GitHub Actions**。点建议工作流的 **Configure**，检查构建和上传步骤后提交。

5. 工作流需部署根目录含入口文件的 Pages 构件。仅切换发布源不会自动生成网站。

6. 即使从分支发布，也可在 **Actions** 查看 Pages 运行中的构建和部署作业。**Settings → Pages → Visit site** 打开发布网址。
