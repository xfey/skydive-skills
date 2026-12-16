---
name: wps-office-sheets-split
title: "按内容拆工作表与按表拆工作簿"
description: "按列值分组或按已有工作表边界生成多个文件。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "源表", "按内容", "按工作表", "拆分表格", "智能工具箱"]
sources:
  - title: "WPS表格拆分表格功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459954395664386"
  - title: "Guide to Using the Split Sheet Feature in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117537085630492674-guide-to-using-the-split-sheet-feature-in-wps-sheets-on-mac"
---

# 按内容拆工作表与按表拆工作簿

Mac 和 Windows 表格均可从 `开始 > 工作表 > 拆分表格` 或 `会员专享 > 智能工具箱` 打开该会员工具。

1. 单张数据表选 **工作表按照内容拆分**，指定数据范围与拆分依据列，按不同列值分组。

2. 表头不参与分组。先清理键值尾部空格，处理空白键，避免多出意外分组。

![源表 · 按内容 · 按工作表](./assets/sheets-split.svg)

3. 原列顺序为 A、B、A 时，两行 A 虽不相邻，仍会归到同一个结果中。

4. 现成分表需各自成文件时选 **工作簿按照工作表拆分**，指定工作表和输出位置。跨表公式可能继续引用原文件。
