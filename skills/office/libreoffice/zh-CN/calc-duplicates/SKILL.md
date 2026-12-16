---
name: libreoffice-calc-duplicates
title: "识别重复记录与提取唯一项"
description: "指定判断重复的字段，保留原始数据区域。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "重复记录", "唯一行", "标准筛选"]
sources:
  - title: "Handle Duplicate Records"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/HandleDuplicateRecords.html"
  - title: "Removing Duplicate Values"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/remove_duplicates.html"
---

# 识别重复记录与提取唯一项

选中数据后使用`数据 > 重复记录`。也可用标准筛选提取唯一行。

1. 选择逐行还是逐列比较。标记标题以将其排除在比较之外。

2. 仅勾选用于匹配的关键字段。即使其他字段不同，两条记录也可能被判为重复。

![比较 · 判重依据 · 操作](./assets/calc-duplicates.svg)

3. 用选择重复项功能定位匹配记录，再决定是否移除。移除会改写选区数据。

4. 要提取唯一值，选中一列并打开`数据 > 更多筛选 > 标准筛选`。将值设为**非空**，勾选**无重复值**，把结果复制到空白区域。
