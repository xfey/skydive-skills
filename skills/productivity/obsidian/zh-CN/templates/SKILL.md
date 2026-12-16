---
name: obsidian-templates
title: "模板插入与日期时间变量"
description: "指定模板文件夹，在光标处展开变量，将模板属性合入当前笔记。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["模板", "插入模板", "日期格式", "时间格式"]
sources:
  - title: "Obsidian 帮助 · 模板"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%A8%A1%E6%9D%BF.md"
  - title: "Obsidian 帮助 · 属性"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%B1%9E%E6%80%A7.md"
---

# 模板插入与日期时间变量

**模板**在光标处插入 Markdown 文件的副本。以后修改模板只影响后续插入。

1. 启用`设置 > 核心插件 > 模板`。在`设置 > 模板 > 模板文件夹位置`选择仓库内的文件夹。每个可复用片段各存为一篇笔记。

2. 在目标笔记按 `⌘P`（`Ctrl+P`），执行**插入模板**并选文件。`{{title}}` 取当前笔记名，`{{date}}` 与 `{{time}}` 取插入时的日期和时间。

![插入时展开的变量](./assets/templates.svg)

3. 在插件内统一设置**日期格式**和**时间格式**，单处可用 `{{date:YYYY/MM/DD}}`、`{{time:HH:mm:ss}}` 覆盖。`MM` 表示月份，`mm` 表示分钟。

4. 模板属性会与已有属性合并。YAML 中的占位符加引号，如 `created: "{{date}}"`，或在源码模式编辑模板以保留花括号。
