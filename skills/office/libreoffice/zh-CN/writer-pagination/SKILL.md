---
name: libreoffice-writer-pagination
title: "段落分页与孤行控制"
description: "让标题与下文同页，限制分页前后最少行数。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "文字流", "孤行", "分页"]
sources:
  - title: "文字流"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/05030200.html"
  - title: "插入和删除分页符"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/page_break.html"
---

# 段落分页与孤行控制

在`格式 > 段落 > 文字流`局部设置，或修改段落样式的同名选项卡以重复使用。

1. 指定段前分页可使每个此类段落另起一页。版式需要变化时指定页面样式。

2. **与下段同页**可让标题跟随下文开头。连续多段使用可能使大段内容一起移页。

![标题 · 分页之前 · 分页之后](./assets/writer-pagination.svg)

3. 短段需要整体保留时可禁止段内分页。长段应允许拆分，以便排到下一页。

4. 可拆分段落可分别指定分页前后最少行数。两边均设为两行可以避免页首或页末出现孤行。
