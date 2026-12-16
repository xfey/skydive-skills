---
name: obsidian-footnotes-comments
title: "脚注引用、行内脚注与注释"
description: "插入编号引用，在侧边栏检查脚注定义，并在阅读视图隐藏编辑注释。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["插入脚注", "脚注视图", "注释/取消注释"]
sources:
  - title: "Obsidian 帮助 · 基本格式语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%9F%BA%E6%9C%AC%E6%A0%BC%E5%BC%8F%E8%AF%AD%E6%B3%95.md"
  - title: "Obsidian 帮助 · 脚注视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E8%84%9A%E6%B3%A8%E8%A7%86%E5%9B%BE.md"
---

# 脚注引用、行内脚注与注释

脚注会生成读者可见的引用。双百分号包围的文字保留在可编辑的源文件中。

1. 按 `⌘P`（`Ctrl+P`）执行**插入脚注**。手写时在句中放 `[^id]`，再另起一行写 `[^id]: 正文`。

2. 相同 ID 连接引用与定义，阅读视图按出现顺序编号。行内脚注写成 `^[正文]`，脱字符放在括号外。

![不同注解语法的渲染结果](./assets/footnotes-comments.svg)

3. 行内脚注只在阅读视图中渲染。若版本提供**脚注视图**，在`设置 > 核心插件`中启用，执行**显示脚注**列出当前笔记的脚注。

4. 选中文字执行**注释/取消注释**，或在两端各加 `%%`。注释可跨行，编辑视图中仍可查看。
