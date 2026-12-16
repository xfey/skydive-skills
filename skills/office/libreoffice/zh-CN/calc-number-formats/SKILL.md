---
name: libreoffice-calc-number-formats
title: "自定义数值格式与累计时间"
description: "设置补零、正负号和累计时长，保留存储值。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "数值格式", "格式码", "累计时间"]
sources:
  - title: "自定义的数字格式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/format_value_userdef.html"
  - title: "数字格式码"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05020301.html"
  - title: "计算时差"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/calc_timevalues.html"
---

# 自定义数值格式与累计时间

按 `⌘1`（`Ctrl+1`）打开**单元格格式**，在**数值**页选择自定义格式。小数及分组符号取决于区域设置。

1. 在**格式码**中，`0` 强制显示数字，`#` 为可选占位。`0000` 将 7 显示为 0007，仍保留数值。

2. 用分号依次分隔正数、负数、零及文本格式。如 `0.00;(0.00);"-";@` 以括号表示负数。

![补零 · 负数 · 累计时长](./assets/calc-number-formats.svg)

3. 用 `[HH]:MM` 显示超过 24 小时的累计时长。`HH:MM` 会在午夜回绕为时钟时间。

4. 添加格式码并应用。在默认计算设置下，显示时的舍入不会改变参与计算的值。
