---
name: powerpoint-excel-chart-links
title: "Excel 图表粘贴方式、刷新与断链处理"
description: "分别选择图表的数据来源和外观主题，控制后续更新方式。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [Excel, 链接数据, 嵌入工作簿, 刷新数据, 编辑链接]
sources:
  - title: "Copy from Excel to another Office program | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/copy-from-excel-to-another-office-program"
  - title: "在 PowerPoint 中插入和更新 Excel 数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/insert-and-update-excel-data-in-powerpoint"
---

# Excel 图表粘贴方式、刷新与断链处理

保存源工作簿。在 Excel 选中图表边框，按 ⌘C（Windows 为 Ctrl+C）复制，在 PowerPoint 展开`开始 > 粘贴`，悬停查看粘贴方式。

1. **使用目标主题**采用演示文稿样式，**保留源格式**沿用 Excel 样式。两种外观均可配合**嵌入工作簿**或**链接数据**。

2. 嵌入图表携带工作簿副本。`图表设计 > 编辑数据`修改该副本。**图片**只保留当前画面，无法再编辑数据。

![链接数据 (刷新)，嵌入工作簿 (本地副本)，图片 (静态快照)](./assets/excel-chart-links.svg)

3. 链接图表需先在 Excel 保存修改，再用`图表设计 > 刷新数据`。链接对象也可右键选**更新链接**。移动工作簿可能导致路径失效。

4. Windows 可在`文件 > 信息 > 编辑指向文件的链接 > 更改源`修复路径。Mac 的粘贴选项随来源和版本变化。缺少**链接数据**时可用嵌入副本，直接更新副本。
