---
name: github-web-artifacts-caches
title: "下载工作流构件与管理缓存"
description: "获取指定运行的输出，按分支和键定位缓存条目。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动化", "Artifacts", "Caches", "Filter caches"]
sources:
  - title: "GitHub Docs · 下载工作流程构件"
    url: "https://docs.github.com/zh/actions/how-tos/manage-workflow-runs/download-workflow-artifacts"
  - title: "GitHub Docs · 管理缓存"
    url: "https://docs.github.com/zh/actions/how-tos/manage-workflow-runs/manage-caches"
---

# 下载工作流构件与管理缓存

1. 以有读取权限的帐户登录，打开 **Actions → 工作流 → 运行记录 → Summary**，滚动到 **Artifacts**。

2. 点构件名下载。多个构建名称类似时核对运行的提交与矩阵变体。

3. 仅已上传且仍在保留期内的输出可用。构件默认保留 90 天，存储库或工作流可缩短期限。

![Artifacts → 某次运行的输出 · Caches → 复用依赖项 · 键与分支 → 定位缓存](./assets/artifacts-caches.svg)

4. 查看依赖复用情况时从侧栏打开 **Actions → Management → Caches**。缓存与运行构件分开管理。

5. 选 **Branch** 并在 **Filter caches** 输入 `key: key-name`，比较匹配条目的大小和上次使用时间。

6. 有写入权限时点目标条目的垃圾桶图标删除缓存。下次未命中可能触发依赖重新构建。
