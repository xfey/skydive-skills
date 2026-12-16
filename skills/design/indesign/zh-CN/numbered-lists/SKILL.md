---
name: indesign-numbered-lists
title: "命名列表与多级连续编号"
description: "让多个文章共用计数器，在上一级编号变化后重启下一级。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["项目符号和编号", "定义列表", "跨文章连续编号"]
sources:
  - title: "定义和管理列表选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/lists-and-numbering/define-and-manage-list-options.html"
  - title: "创建多级列表"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/lists-and-numbering/create-multi-level-lists.html"
  - title: "重新启动或继续编号列表"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/lists-and-numbering/restart-or-continue-numbered-lists.html"
  - title: "使用段落样式创建连续列表"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/lists-and-numbering/create-a-running-list.html"
---

# 命名列表与多级连续编号

命名列表把带编号的段落关联起来，中间可穿插其他正文或独立框架。

1. **计数器**　打开 `文字 > 项目符号和编号列表 > 定义列表`，新建列表并启用跨文章连续编号。书籍需要连续编号时再启用从上一文档接续。

2. **样式**　在 `段落样式选项 > 项目符号和编号` 中选编号，每级样式指定同一列表。项目符号只使用符号，无需递增序号。

![共用列表 · 另一篇文章接续计数 · 第 1 级后重新编号 · 第 2 级回到 1](./assets/numbered-lists.svg)

3. **层级**　设为第 2 级，用**插入编号占位符**把第 1 级放到当前编号前。`^1.^#^t` 依次表示上级编号、句点、本级编号和制表符。设置第 1 级变化后重启第 2 级。

4. **位置**　左缩进取正值，首行缩进取相反数，制表位设在正文起点。用**继续编号**取消局部重新起算。需要严格按阅读顺序编号时将框架串接。
