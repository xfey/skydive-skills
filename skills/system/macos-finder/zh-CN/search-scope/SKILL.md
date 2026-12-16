---
name: macos-finder-search-scope
title: "访达搜索范围与默认位置"
description: "将查询限制在当前目录树，或扩大到 Mac 上已编入索引的位置。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["查找", "这台 Mac", "搜索当前文件夹"]
sources:
  - title: "更改访达设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp2803/26/mac/26"
  - title: "在访达中缩小搜索结果范围 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh15155/26/mac/26"
---

# 访达搜索范围与默认位置

将查询限制在当前目录树，或扩大到 Mac 上已编入索引的位置。

1. 先进入要搜索的文件夹，选取`文件 > 查找`（`⌘F`），当前窗口会显示搜索栏和范围控件。

2. 键入搜索词并按 Return。在“搜索”栏点按文件夹名称可包含本层及下级，点按“这台 Mac”则扩大范围。

3. 要设定长期默认值，前往`访达 > 设置 > 高级 > 当执行搜索时`。

![这台 Mac → 已编入索引的位置 · 文件夹名称 → 本层和所有下级 · 上次范围 → 沿用上次选择](./assets/diagram.svg)

4. 选“搜索当前文件夹”从当前目录开始，或选“搜索这台 Mac”扩大起始范围。“使用以前的搜索范围”会沿用上次的选择。

5. 点按搜索栏下方的 **+**，选“名称”将匹配限制在文件名。直接输入的搜索词也可能匹配已索引的正文。

6. 按 `⌥⌘P` 在路径栏定位结果。即使选择“这台 Mac”，被排除的文件夹或网络共享也可能因聚焦索引限制而缺少结果。
