---
name: indesign-kerning-tracking
title: "度量与视觉字距微调、字距调整"
description: "使用字体配对数据或按轮廓计算间距，区分字偶和整段选字的调整。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["字距微调", "字距调整", "度量", "视觉"]
sources:
  - title: "调整字符间的字距微调"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/adjust-kerning.html"
  - title: "使用字符跟踪调整文本间距"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/adjust-tracking.html"
---

# 度量与视觉字距微调、字距调整

字距微调控制两个字符间的距离。字距调整在原有字偶间距上统一增减选区的间隔。

1. **度量**　在 `文字 > 字符` 的字距微调中选**度量**，读取字体自带的字偶数据。没有配对数据时，不会得到该字体的专门补偿。

2. **视觉**　选取一段文字后选**视觉**，按相邻字形轮廓计算间距，适用于字体或字号交界处。

![字偶微调 · 改变一个间隔 · 字距调整 · 改变选区内各间隔](./assets/kerning-tracking.svg)

3. **手动字偶**　将插入点放在两个字母之间。按 `⌥←/→`（`Alt+←/→`）缩小或增大间距。在 `首选项 > 单位和增量 > 字距微调/字距调整` 设定步长。

4. **选区**　选中文字后用相同按键调整整段字距。数值以千分之一 em 为单位。20 pt 时 +25 表示每个间隔增加 0.5 pt。字距调整归零后仍保留字偶微调。
