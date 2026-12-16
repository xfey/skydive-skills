---
name: indesign-section-numbering
title: "章节起始页码与当前页码标记"
description: "重新起算页码，切换数字样式，用前缀区分不同章节的同号页面。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["页码和章节选项", "当前页码", "章节前缀"]
sources:
  - title: "添加自动更新页码和节标记"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/add-page-numbers-and-markers.html"
  - title: "文档页码选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/document-numbering-options.html"
  - title: "更改页面和章节编号格式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/change-number-formatting.html"
---

# 章节起始页码与当前页码标记

章节设置决定逻辑页码。文本框架中的标记负责在页面上显示该号码。

1. **放置标记**　在 `窗口 > 页面` 打开主页跨页。在文本框架中执行 `文字 > 插入特殊字符 > 标记 > 当前页码`。对页另一侧也放置标记。主页显示前缀，文档页面显示页码。

2. **章节起点**　选择文档页面，执行 `版面 > 页码和章节选项`。启用**开始章节**。自动页码接续上一节。

![自动页码 · 罗马数字样式 · 新章节 · 起始页码 1 · 包含前缀 B-](./assets/section-numbering.svg)

3. **重排**　在**起始页码**输入阿拉伯数字，如 1，再在样式中选择罗马或阿拉伯数字。奇偶变化可能使页面换边。

4. **区分同号页**　设置独立的**章节前缀**，如 `B-`，即可用 `B-1` 指定页面。勾选**编排页码时包含前缀**才会印出前缀。章节标志符是从标记子菜单另行插入的文字。
