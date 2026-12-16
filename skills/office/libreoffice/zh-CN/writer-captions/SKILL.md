---
name: libreoffice-writer-captions
title: "题注序列与图表引用"
description: "分别维护图与表的计数序列，复用自动生成的编号。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "题注", "类别", "编号"]
sources:
  - title: "使用标题"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/captions.html"
  - title: "插入交叉引用"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/references.html"
---

# 题注序列与图表引用

选中对象后选择`插入 > 题注`，Writer 会生成与之关联的编号题注。

1. 类别决定编号序列。不同类别分别计数。

2. 选择编号格式和题注位置。分隔符位于自动标签与说明文字之间。

![类别 · 序列 · 引用](./assets/writer-captions.svg)

3. 用`插入 > 交叉引用`选择题注类别，可插入编号、类别与编号或说明文字。

4. 调整顺序后按 `F9` 更新字段。改写说明时保留自动编号字段。
