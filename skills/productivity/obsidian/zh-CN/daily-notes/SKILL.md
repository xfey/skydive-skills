---
name: obsidian-daily-notes
title: "日记路径、模板与启动行为"
description: "自动生成日期子目录，为新日记套用模板，并在启动时打开当天日记。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["日记", "日期格式", "日记模板位置", "默认打开文件"]
sources:
  - title: "Obsidian 帮助 · 日记"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%97%A5%E8%AE%B0.md"
  - title: "Obsidian 帮助 · 设置"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E8%AE%BE%E7%BD%AE.md"
  - title: "Obsidian 帮助 · 属性"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%B1%9E%E6%80%A7.md"
  - title: "Obsidian 桌面版界面译文"
    url: "https://github.com/obsidianmd/obsidian-translations/blob/master/translations/zh.txt"
---

# 日记路径、模板与启动行为

日期格式决定当天日记对应的文件。重复执行命令会打开同一路径。

1. 启用`设置 > 核心插件 > 日记`。在`设置 > 日记`用**新笔记的存放位置**指定父目录，设置**日期格式**。文件名默认为 `YYYY-MM-DD`。

2. 用 `YYYY/MM/YYYY-MM-DD` 创建年、月子文件夹。每个斜杠分隔一级路径。**日记模板位置**指向新建日记时复制的 Markdown 文件。

![日期格式生成多级路径](./assets/daily-notes.svg)

3. 按 `⌘P`（`Ctrl+P`）执行**打开/创建今天的日记**。用**打开前一天的日记**和**打开后一天的日记**在已有日记间切换。日期属性也可直接链接到对应日记。

4. 新版启动选项位于`设置 > 文件与链接 > 默认打开文件 > 日记`。旧版的启动开关在日记插件自身的设置内。
