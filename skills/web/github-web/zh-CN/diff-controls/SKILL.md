---
name: github-web-diff-controls
title: "差异布局、文件筛选与审查进度"
description: "隐藏空白差异，检查单次提交并跟踪未读文件。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["拉取请求", "Files changed", "Split", "Unified", "Viewed", "Hide whitespace"]
sources:
  - title: "GitHub Docs · 审查拉取请求中的建议更改"
    url: "https://docs.github.com/zh/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request"
  - title: "GitHub Docs · 评论拉取请求"
    url: "https://docs.github.com/zh/pull-requests/how-tos/review-pull-requests/commenting-on-a-pull-request"
---

# 差异布局、文件筛选与审查进度

1. 打开 **Pull requests → 拉取请求 → Files changed → ⚙**。**Unified** 交错显示删增行，**Split** 左旧右新。

2. 启用 **Hide whitespace**，或在差异网址加 `?w=1`（已有参数时加 `&w=1`）。布局选择跨拉取请求生效，空白设置只针对当前请求。检查缩进时恢复空白显示。

3. 展开文件树，点路径定位。打开 **File filter** 按扩展名（如 `.ts`）筛选，或隐藏已查看文件。

![Unified → 单栏交错 · Split → 新旧并排 · Viewed → 折叠文件](./assets/diff-controls.svg)

4. 从 **Changes from all commits** 下拉菜单选择单次提交，也可打开 **Commits → SHA**。回到 **Files changed** 查看整体差异。

5. 勾选文件标题中的 **Viewed** 折叠文件，进度指示器会统计你已查看的文件数。

6. 文件再次修改时勾选会清除。统计剩余文件前先取消筛选。标为已查看不会提交批准。
