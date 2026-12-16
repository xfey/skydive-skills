---
name: libreoffice-calc-validity
title: "数据有效性与出错操作"
description: "限制键入值，提供选择列表并找出已有的无效数据。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "数据有效性", "选择列表", "无效数据"]
sources:
  - title: "单元格内容的有效性"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/validity.html"
  - title: "条件"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12120100.html"
  - title: "错误报告"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12120300.html"
---

# 数据有效性与出错操作

选中输入单元格，打开`数据 > 数据有效性`。规则随各单元格保存。

1. 选择数字、日期或文本长度条件并设定边界，另行指定是否允许空白单元格。

2. 固定选项用列表，引用一列数据用**单元格区域**。启用**显示选择列表**可显示下拉箭头。

![条件 · 输入 · 停止](./assets/calc-validity.svg)

3. 填写输入提示并启用出错警告。**停止**会拒绝无效输入，警告方式可允许用户继续。

4. 粘贴可能绕过输入检查。用`工具 > 侦探 > 标记无效的数据`圈出违反当前规则的单元格。
