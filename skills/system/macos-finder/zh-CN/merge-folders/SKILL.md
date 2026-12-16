---
name: macos-finder-merge-folders
title: "合并或替换同名文件夹"
description: "判断何时能合并独有内容，以及何时需要处理同名冲突。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["合并", "替换", "按住 Option 拖移"]
sources:
  - title: "以文件夹形式整理文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh26885/26/mac/26"
  - title: "拖放项目 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh35852/mac"
---

# 合并或替换同名文件夹

判断何时能合并独有内容，以及何时需要处理同名冲突。

1. 在访达中按住 `⌥` 拖移文件夹，放到另一个同名文件夹所在的**上层目录**，使两者处在同一级。

2. 若放到同名文件夹图标上，会尝试嵌套拷贝。可拖到上层目录的空白处，或用第二个标签页显示上层目录。

3. 若出现“合并”，选取它可在目标中保留两边独有的项目。下图假定两份 B 完全相同。

![来源 / 目标 → A + B    │    B + C · 合并 → A + B + C · 替换 → A + B](./assets/diagram.svg)

4. “替换”会用拖入的文件夹取代目标文件夹。仅存在于目标的 C 可能随之消失。

5. 至少一边包含另一边没有的项目时，访达才可能提供“合并”。同名文件版本不同时，可能只有“停止”和“替换”。

6. 要保留两个版本，选“停止”，按空格键预览冲突文件，按 Return 为其中一份改名，再重新拷贝。
