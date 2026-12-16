---
name: obsidian-properties-sidebar
title: "当前笔记属性与全库属性管理"
description: "在侧栏编辑当前笔记的值，查找属性使用位置并在全库重命名。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["属性列表", "显示所有笔记属性", "显示当前笔记的属性列表"]
sources:
  - title: "Obsidian 帮助 · 属性列表"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%B1%9E%E6%80%A7%E5%88%97%E8%A1%A8.md"
  - title: "Obsidian 帮助 · 属性"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%B1%9E%E6%80%A7.md"
  - title: "Obsidian 帮助 · 别名"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%88%AB%E5%90%8D.md"
---

# 当前笔记属性与全库属性管理

**属性列表**提供两个侧栏视图，一个跟随活动文件，另一个汇总全库属性名。

1. 启用`设置 > 核心插件 > 属性列表`。按 `⌘P`（`Ctrl+P`）运行**显示当前笔记的属性列表**。即使正文隐藏属性，也能在侧栏编辑**笔记属性**。

2. 执行**显示所有笔记属性**打开**添加笔记属性**视图。可按名称或**使用频次（从高到低）**排列。点击属性名，搜索框会自动填入属性表达式。

![从单篇笔记的值查到使用该属性的全部文件](./assets/properties-sidebar.svg)

3. 在**添加笔记属性**视图右键单击属性名可在全库重命名。在**笔记属性**中改值只影响当前文件。

4. 保留内置列表键的英文拼写。`aliases` 提供别名，`tags` 存放不带 `#` 的标签，`cssclasses` 填写不带点号的 CSS 类名。
