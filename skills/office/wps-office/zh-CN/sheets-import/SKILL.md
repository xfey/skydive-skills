---
name: wps-office-sheets-import
title: "导入文本文件与工作表数据"
description: "载入数据前设置编码、分隔符和源字段。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "获取数据", "编码", "分隔符", "文本"]
sources:
  - title: "WPS表格导入数据功能使用指南"
    url: "https://help.wps.cn/c/et-dyyfx/2104459973991452673"
  - title: "WPS表格数据区域属性功能使用指南"
    url: "https://help.wps.cn/c/et-dyyfx/2104459974255693826"
  - title: "Guide to Importing Data in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120360702097833986-guide-to-importing-data-in-wps-sheets-on-mac"
---

# 导入文本文件与工作表数据

在表格中选中目标区域左上角，点 `数据 > 获取数据 > 导入数据`，本地源选 **直接打开数据文件**。

1. CSV 或 TXT 按原文件选择编码。中文乱码时先区分 UTF-8 与旧版中文编码。

2. 预览挤成一列时改选逗号或制表符。向导可设列类型时，把编号列预先设为文本，保留前导零。

![编码 · 分隔符 · 文本](./assets/sheets-import.svg)

3. ET 或 XLSX 文件需选源表并勾选可用字段，目标单元格下方和右侧要留出展开空间。

4. 保留连接的数据区域可用 `数据 > 全部刷新` 重新读取源数据。静态副本没有可刷新的连接。
