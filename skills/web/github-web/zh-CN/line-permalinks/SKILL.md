---
name: github-web-line-permalinks
title: "提交永久链接与行范围"
description: "固定文件版本，在议题或审查中引用准确的代码行。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Copy permalink", "Reference in new issue", "Line range"]
sources:
  - title: "GitHub Docs · 创建指向代码段的永久链接"
    url: "https://docs.github.com/zh/get-started/writing-on-github/working-with-advanced-formatting/creating-a-permanent-link-to-a-code-snippet"
  - title: "GitHub Docs · 获取文件的永久链接"
    url: "https://docs.github.com/zh/repositories/working-with-files/using-files/getting-permanent-links-to-files"
  - title: "GitHub Docs · 创建议题"
    url: "https://docs.github.com/zh/issues/tracking-your-work-with-issues/using-issues/creating-an-issue"
---

# 提交永久链接与行范围

1. 在 **Code → 文件** 按 `y`，地址栏中的分支路径变为含完整提交 SHA 的永久链接。

2. 点行号 10 得到 `#L10`。按住 Shift 点行号 25，选中第 10 至 25 行，片段为 `#L10-L25`。

3. 点选区旁的 **… → Copy permalink**，一次复制含版本和行范围的链接。

![/blob/main/ → 随分支移动 · /blob/7fa2bc…/ → 固定版本 · #L10-L25 → 包含首尾行](./assets/line-permalinks.svg)

4. 在同一存储库的评论中独占一行粘贴，可展开代码片段。跨库引用时通常显示为链接。

5. 要新建议题，点选区旁的 **… → Reference in new issue**，GitHub 会把引用填入议题正文。

6. 在 **Files changed** 的文件菜单选 **View file**（或 **View**）打开完整文件，行号就只对应一个版本，避免混淆差异两侧。
