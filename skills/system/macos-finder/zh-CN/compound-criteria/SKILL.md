---
name: macos-finder-compound-criteria
title: "嵌套“任一”“所有”和“无”条件"
description: "让访达接受多种文件类型，同时要求所有结果满足共同限制。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["布尔搜索", "任一", "所有", "无"]
sources:
  - title: "在访达中缩小搜索结果范围 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh15155/26/mac/26"
  - title: "创建或更改智能文件夹 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp2804/26/mac/26"
---

# 嵌套“任一”“所有”和“无”条件

让访达接受多种文件类型，同时要求所有结果满足共同限制。

1. 按 `⌘F`，若还没有条件行，点按搜索栏下方的 **+**。最外层的普通条件必须全部匹配。

2. 按住 `⌥`，条件行的 **+** 变成“更多”（…）。点按它建立布尔分组。缩进表示各组控制的条件行。

3. 将分组设为“任一”。在组内添加两行“种类”，分别选 PDF 和图像。文件满足其中一项即可。

![所有 → 两组都必须成立 · 任一 → PDF 或图像 · 无 → 排除名称含草稿或临时的项目](./assets/diagram.svg)

4. “所有”要求每个子条件成立。创建日期等共同限制要放在“任一”组外，才能作用于两种文件。

5. 在同一级加入“无”组，下面设两行“名称包含”，分别输入“草稿”和“临时”。任一行匹配都会排除该文件。

6. 用 **−** 移除放错层级的条件。两种不同“种类”若放在“所有”下，可能没有结果。改到“任一”组后再点按“保存”。
