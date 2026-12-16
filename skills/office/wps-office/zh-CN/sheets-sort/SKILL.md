---
name: wps-office-sheets-sort
title: "多条件排序与扩展选区"
description: "按关键字优先级、值或颜色排序，保持整行对应关系。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "自定义排序", "原始顺序", "主要关键字", "次要关键字"]
sources:
  - title: "WPS表格排序功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459954924146689"
  - title: "WPS Sheets Sorting Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117807892692774914-wps-sheets-sorting-feature-guide-for-mac"
---

# 多条件排序与扩展选区

在表格数据区内选 `数据 > 排序 > 自定义排序`，范围包含同一记录的全部列。

1. 提示时选 **扩展选定区域**，让同行数据一起移动。单独排序某一列会改变它与邻列的对应关系。

2. 确认标题行，设主要关键字、排序依据和次序。文本型数字可能按字符排列，10 会排在 2 前。

![原始顺序 · 主要关键字 · 次要关键字](./assets/sheets-sort.svg)

3. 用 **添加条件** 设置次要关键字，仅在主键相同时继续比较。优先级高的条件放上方。

4. 颜色排序可选单元格颜色或字体颜色，指定优先颜色。多种颜色需分次添加条件。
