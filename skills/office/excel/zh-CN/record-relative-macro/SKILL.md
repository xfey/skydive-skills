---
name: excel-record-relative-macro
title: "录制宏：相对引用与宏保存位置"
description: "以活动单元格为起点录制相对操作，区分当前工作簿和个人宏工作簿。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [录制宏, 相对引用, VBA, 启用宏的工作簿]
sources:
  - title: "使用宏录制器自动执行任务 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/automate-tasks-with-the-macro-recorder"
  - title: "在 Excel 中运行宏 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/run-a-macro-in-excel"
  - title: "创建并保存一个工作簿中的所有宏 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/copy-your-macros-to-a-personal-macro-workbook"
  - title: "Excel 录制宏并查看宏代码 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-record-macro/"
  - title: "Macro Recorder in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/vba/examples/macro-recorder.html"
---

# 录制宏：相对引用与宏保存位置

**使用相对引用** 记录相对活动单元格的偏移量。Mac 在 `Excel > 偏好设置 > 功能区和工具栏`、Windows 在 `文件 > 选项 > 自定义功能区` 勾选 **开发工具**。

1. 选中三个标题中最左边的 A2。录制前在 **开发工具** 中打开 **使用相对引用**。

2. 选 `开发工具 > 录制宏`，名称填 **StyleBand**，**保存在** 选 **当前工作簿**，点 **确定**。
3. 按住 Shift 连按两次右方向键扩展选区。在 **开始** 设置 **加粗** 和填充色，再选 `开发工具 > 停止录制`。

![从起点向右扩展两列](./assets/record-relative-macro.svg)

4. 选 D8，点 `开发工具 > 宏 > StyleBand > 运行`。D8:F8 应套用格式。若又改到 A2:C2，检查相对引用开关并重新录制。

5. 完成后关闭相对引用开关。另存为 **Excel 启用宏的工作簿 (.xlsm)** 以保留 VBA。若要跨工作簿复用，录制时选择 **个人宏工作簿**，退出 Excel 时保存对它的修改。
