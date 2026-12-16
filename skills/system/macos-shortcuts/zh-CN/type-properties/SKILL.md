---
name: macos-shortcuts-type-properties
title: "类型转换与属性提取"
description: "在变量编辑器中用不同类型读取同一对象的属性。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["类型", "内容图", "文件", "图像", "日期"]
sources:
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
  - title: "“内容图”引擎 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd4618db957/7.0/mac/26"
  - title: "输入类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd7644168e1/7.0/mac/26"
---

# 类型转换与属性提取

在变量编辑器中用不同类型读取同一对象的属性。

1. 点按变量记号，打开**类型**。“内容图”会在这次引用时尝试将值转换为所选类型。

2. 选**文件**，在类型下方选择**名称**或**文件扩展名**。记号会改为输出选中的详细信息。

3. 将相同来源用作**图像**，可读取**宽度**、**高度**或**拍摄日期**。缺少相机元数据时，属性可能为空。

![文件 — 名称与扩展名 · 图像 — 宽度与高度 · 日期 — 自定义格式](./assets/diagram.svg)

4. 对可识别的时间戳选**日期**并调整格式。转为**文本**前保留日期类型的引用以供计算。

5. 对 JSON 对象选**词典**，再传给**获取词典值**。将它插入一段文字中会使其转为文本。
