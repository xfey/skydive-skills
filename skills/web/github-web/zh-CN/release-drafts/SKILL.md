---
name: github-web-release-drafts
title: "发行版草稿、二进制文件与最新版"
description: "绑定发行版标记，控制下载者看到的发布状态。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Releases", "Pre-release", "Latest", "Assets"]
sources:
  - title: "GitHub Docs · 管理存储库中的发行版"
    url: "https://docs.github.com/zh/repositories/releasing-projects-on-github/managing-releases-in-a-repository"
  - title: "GitHub Docs · 关于发行版"
    url: "https://docs.github.com/zh/repositories/releasing-projects-on-github/about-releases"
---

# 发行版草稿、二进制文件与最新版

1. 在存储库右侧栏点 **Releases → Draft a new release → Choose a tag**。

2. 选现有标记，或输入版本号点 **Create new tag**。新标记用 **Target** 选含目标提交的分支。

3. 填写 **Release title** 和发行说明。将二进制文件拖入附件区并等待上传完成。GitHub 另行提供源码压缩包。

![Save draft → 尚未发布 · Pre-release → 已发布的预览版 · Latest → 标为最新的稳定版](./assets/release-drafts.svg)

4. **Save draft** 保留未发布草稿。勾选 **This is a pre-release** 后点 **Publish release** 则会公开预发行版。

5. 稳定版本可勾选 **Set as latest release** 明确指定 Latest。草稿和预发行版不能设为最新版。

6. 附件齐全后点 **Publish release**。不可变发行版发布后会锁定标记与资产，说明仍可编辑。
