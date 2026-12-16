---
name: wps-office-sheets-protection
title: "锁定单元格、允许编辑区域与结构保护"
description: "开放指定输入区，同时保护公式与工作簿结构。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "保护工作表", "输入区", "公式区", "结构"]
sources:
  - title: "WPS表格保护工作表功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459915136978946"
  - title: "WPS表格允许编辑区域功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459916630151169"
  - title: "WPS表格保护工作簿功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459914885320706"
  - title: "Guide to Using the Protect Sheet Feature in WPS Sheets for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2120782475400499201-guide-to-using-the-protect-sheet-feature-in-wps-sheets-for-mac"
---

# 锁定单元格、允许编辑区域与结构保护

在未保护的表格中选中输入格，右键 `设置单元格格式 > 保护`，取消 **锁定**。公式格保持锁定。

1. 选 `审阅 > 保护工作表`，勾选允许的操作。启用工作表保护后，锁定标记才生效。

2. 若需分区密码，在保护前用 `审阅 > 允许用户编辑区域 > 新建`，指定引用范围与区域密码。该项随版本提供。

![输入区 · 公式区 · 结构](./assets/sheets-protection.svg)

3. 区域密码仅开放对应区域。**撤销工作表保护** 使用工作表密码，可解除整表限制。

4. 选 `审阅 > 保护工作簿 > 结构` 限制移动、删除和重命名工作表。文件打开密码需另设加密。
