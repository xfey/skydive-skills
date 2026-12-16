---
name: excel-repair-workbook-links
title: "工作簿链接：查找外部引用、更新与更改源"
description: "定位外部公式并刷新数值，区分更改源和断开链接对公式的影响。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [windows]
tags: [工作簿链接, 更改源, 外部引用]
sources:
  - title: "管理工作簿链接 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/manage-workbook-links"
  - title: "External References in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/external-references.html"
---

# 工作簿链接：查找外部引用、更新与更改源

外部引用由工作簿、工作表和地址组成，例如 `='[源表.xlsx]数据'!$B$2`。Windows 版 **更改源** 可批量修改引用同一源文件的公式中的工作簿部分。

1. 按 Ctrl+F 展开 **选项**。**范围** 选 **工作簿**，**查找范围** 选 **公式**，输入 `[源表.xlsx]`，点 **查找全部**。

2. Microsoft 365 Windows 版在 `数据 > 查询和连接` 组点 **工作簿链接**。按路径找到原来源。
3. 在该文件旁点 `… > 更改源`，选新工作簿。旧版用 `数据 > 编辑链接 > 更改源`。

![替换文件位置后仍指向同一单元格](./assets/repair-workbook-links.svg)

4. 刷新链接，将源表 B2 与报表中直接引用它的值对照。若工作表也改了名，须另行修正公式。

5. **断开链接** 会把链接公式转为当前值，仅制作静态副本时使用。另到 `公式 > 名称管理器` 检查名称中的外部引用。
