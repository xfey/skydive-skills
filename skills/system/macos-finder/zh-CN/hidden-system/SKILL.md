---
name: macos-finder-hidden-system
title: "显示隐藏文件与搜索系统位置"
description: "区分访达的显示开关与聚焦对不可见文件、系统文件的搜索条件。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["隐藏文件", "系统文件", "文件可见性"]
sources:
  - title: "在访达中缩小搜索结果范围 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh15155/26/mac/26"
  - title: "直接前往特定文件夹 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1236/26/mac/26"
---

# 显示隐藏文件与搜索系统位置

区分访达的显示开关与聚焦对不可见文件、系统文件的搜索条件。

1. 在访达窗口按 `⇧⌘.`，显示包括点号开头文件在内的隐藏项目。再按一次隐藏。磁盘上的文件属性保持不变。

2. 已知位置时，用`前往 > 前往文件夹`（`⇧⌘G`）输入 `~/Library` 或绝对路径。即使隐藏也可直接前往。

3. 要改变搜索结果，按 `⌘F` 选定范围，点按 **+**，在第一个属性菜单选“其他”，搜索“系统文件”。

![⇧⌘. → 浏览时显示隐藏项 · 系统文件 → 包括 · 文件可见性 → 不可见项目](./assets/diagram.svg)

4. 选择“系统文件”并设为“包括”。这会纳入系统项目，匹配的普通文件仍会出现。

5. 再从“其他”搜索“不可见”或“可见性”，添加文件可见性条件。选择“不可见项目”只看隐藏匹配项，或选“可见或不可见”兼顾两类。常用属性可勾选“在菜单中”。

6. 这些条件筛选的是索引结果。若聚焦排除了某个目录，可前往已知路径并按 `⇧⌘.` 浏览。访问仍受权限限制。
