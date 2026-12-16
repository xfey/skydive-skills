---
name: obsidian-callouts
title: "标注类型、自定义标题与嵌套折叠"
description: "用首行语法控制标注图标、初始展开状态和引用层级。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["插入标注", "标注类型", "提示", "警告"]
sources:
  - title: "Obsidian 帮助 · 标注"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E6%A0%87%E6%B3%A8.md"
  - title: "Obsidian 帮助 · 基本格式语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%9F%BA%E6%9C%AC%E6%A0%BC%E5%BC%8F%E8%AF%AD%E6%B3%95.md"
---

# 标注类型、自定义标题与嵌套折叠

标注以引用中的类型标记开始。正文每行都要保留相同层级的引用前缀。

1. 选中文字后按 `⌘P`（`Ctrl+P`）执行**插入标注**，或输入 `> [!tip] 标题`。省略标题即显示类型的默认标题。

2. 在实时阅览中右键单击标题可更改类型。`note`、`info`、`tip`、`warning`、`danger`、`quote` 对应不同的图标与颜色。

![右方括号后的符号决定初始状态](./assets/callouts.svg)

3. 在 `]` 后紧跟 `+` 或 `-`，分别表示初始展开或折叠。点击箭头切换状态。

4. 用 `> > [!info]` 嵌套标注，内层正文以 `> >` 开头。只含 `>` 的一行可分隔外层标注内的段落。
