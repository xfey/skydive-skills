---
name: macos-finder-view-defaults
title: "默认视图与文件夹大小合计"
description: "控制哪些文件夹沿用布局，在列表视图中计算目录大小。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["查看显示选项", "用作默认", "计算所有大小"]
sources:
  - title: "更改文件夹的显示方式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchldaafb302/mac"
  - title: "获取文件、文件夹和磁盘信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1774/mac"
---

# 默认视图与文件夹大小合计

控制哪些文件夹沿用布局，在列表视图中计算目录大小。

1. `显示 > 查看显示选项`（`⌘J`）作用于最前方文件夹的当前视图。要统计大小，先按 `⌘2` 切到列表视图。

2. 显示“大小”栏并勾选“计算所有大小”。访达统计内容时会逐步填入文件夹大小，短横线可能表示尚未算完。

3. 合计显示后按“大小”排序。在速度较慢的共享宗卷或多层目录中，若浏览变慢可关闭计算。

![始终以此视图打开 → 当前文件夹 · 以此视图浏览 → 下级文件夹 · 用作默认 → 其他同视图文件夹](./assets/diagram.svg)

4. “始终以列表视图打开”固定当前文件夹的打开方式。“以列表视图浏览”让进入下级文件夹时沿用此视图。

5. 若某个子文件夹单独切换了视图，在该目录按 `⌘J`，取消其“始终以…打开”和“以…浏览”设置，保留上层的设置。

6. “用作默认”给采用同一视图的其他文件夹提供默认设置，单独指定的设置仍可能保留。分栏视图没有此按钮。
