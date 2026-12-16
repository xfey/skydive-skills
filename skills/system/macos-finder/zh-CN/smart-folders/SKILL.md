---
name: macos-finder-smart-folders
title: "保存与修改智能文件夹"
description: "把可复用的搜索放到边栏，区分实时结果与原件的实际位置。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["新建智能文件夹", "添加到边栏", "显示搜索条件"]
sources:
  - title: "创建或更改智能文件夹 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp2804/26/mac/26"
  - title: "在访达中缩小搜索结果范围 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh15155/26/mac/26"
---

# 保存与修改智能文件夹

把可复用的搜索放到边栏，区分实时结果与原件的实际位置。

1. `文件 > 新建智能文件夹`（`⌥⌘N`）可开始创建搜索。要限定目录，也可先进入该目录，按 `⌘F`，在“搜索”栏点按其名称。

2. 输入短语或选取搜索建议。点按 **+** 添加“种类”“上次打开日期”等属性。选“其他”可查看完整列表。

3. 要自动滚动日期范围，可将相对时间设为最近 7 天。新匹配项会出现，超过期限的项目自动退出结果。

![规则 → 种类 + 日期 · 保存 → .savedSearch · 添加到边栏 → 随时查看实时结果](./assets/diagram.svg)

4. 点按“保存”，填写名称和位置，勾选“添加到边栏”并保存。`.savedSearch` 文件保存查询规则，存放位置不会改变搜索范围。

5. 打开智能文件夹，选取`操作（…）> 显示搜索条件` 修改规则。如果找不到操作按钮，先加宽窗口，再保存更改。

6. 移除边栏入口或删除已存搜索会保留匹配文件。在结果中把某项移到废纸篓则作用于原件。按 `⌥⌘P` 可查看实际位置。
