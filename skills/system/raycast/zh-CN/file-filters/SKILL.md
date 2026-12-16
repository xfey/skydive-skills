---
name: raycast-file-filters
title: "筛选文件与调整索引范围"
description: "区分目录、文件名、文稿正文与截屏识别文字的搜索方式。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["File Search", "Search Scopes", "Content Search", "Search Screenshots", "搜索计算"]
sources:
  - title: "File Search · Raycast Manual"
    url: "https://manual.raycast.com/file-search"
  - title: "Screenshots · Raycast Manual"
    url: "https://manual.raycast.com/screenshots"
  - title: "macOS Changelog · Raycast"
    url: "https://www.raycast.com/changelog/macos"
---

# 筛选文件与调整索引范围

区分目录、文件名、文稿正文与截屏识别文字的搜索方式。

1. 在 **Search Files** 输入 `reports/` 匹配文件夹。浏览目录时按 `⇧⌘P` 打开 **Sort Folder By**，按名称、创建或修改日期排序。

2. 在 **Settings → File Search → Search Scopes** 加入缺失目录并授权。搜索已挂载的共享盘时打开 **Index Network & Removable Drives**。

3. **Ignore Patterns** 接受逗号分隔的通配模式，如 `*.log, build/**`。若已启用 **Use Ignore Files**，还要检查目录内的 `.gitignore` 和 `.rayignore`。

![reports/ → 按名称匹配目录 · Content Search → 按文稿正文匹配 · Search Screenshots → 用 text:invoice 搜图中文字](./assets/diagram.svg)

4. 要搜点号开头的隐藏文件，打开 **Include Hidden Files**。目录频繁改写时，去 **Excluded Automatically** 检查是否被自动排除。

5. 打开 **Content Search** 匹配文稿正文。若选项呈灰色，检查 Spotlight 是否索引这些目录。用 `⌘K → Index Files` 可重新扫描 Raycast 文件列表。

6. 查图片里的文字要在 **Search Screenshots** 启用 **Text Recognition**。可组合 `text:invoice` 和 `date:yesterday`，只查文件名则用 `name:invoice`。
