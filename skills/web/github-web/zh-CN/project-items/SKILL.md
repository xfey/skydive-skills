---
name: github-web-project-items
title: "项目条目与草稿转换"
description: "批量添加存储库条目，或把项目内草稿转为议题。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Draft issue", "Convert to issue"]
sources:
  - title: "GitHub Docs · 将项目添加到 项目"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project"
  - title: "GitHub Docs · 将草稿议题转换为议题"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/managing-items-in-your-project/converting-draft-issues-to-issues"
---

# 项目条目与草稿转换

1. 打开 **Projects → 项目**。在表格底行粘贴议题或拉取请求网址，按 Enter 添加。

2. 输入 `#` 选库并按标题搜索。批量添加用 **+ → Add item from repository → Add selected items**。

3. 在项目中按 **⌘K**（Windows/Linux 用 **Ctrl+K**），搜索 **Add items** 也可打开选择器。

![粘贴网址 → 关联已有条目 · 输入标题 → 项目草稿 · Convert to issue → 选择存储库](./assets/project-items.svg)

4. 仅输入标题并按 Enter 会创建项目内的草稿议题。点标题可补充 Markdown 正文并 **Save**。

5. 草稿可设被分配者和自定义字段。处于草稿状态时，提及和分配不会通知相关人员。

6. 打开行或卡片菜单 → **Convert to issue**，选择目标存储库。转换后即可设置库内标签和里程碑。
