---
name: wps-office-sheets-names
title: "名称管理器与混合引用"
description: "定义工作簿名称，判断填充时行列引用如何变化。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "名称管理器", "相对引用", "混合引用", "绝对引用"]
sources:
  - title: "WPS表格名称管理器功能使用指南"
    url: "https://help.wps.cn/c/et-gsyhs/2104459971277737986"
  - title: "Guide to Using the Name Manager Feature in WPS Sheets for Mac"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2119729192390668289-guide-to-using-the-name-manager-feature-in-wps-sheets-for-mac"
  - title: "Relative reference, absolute reference, and mixed reference"
    url: "https://www.wps.com/academy/relative-reference-absolute-reference-and-mixed-reference/1861725/"
---

# 名称管理器与混合引用

在表格中框选区域，在 **名称框** 输入名称后按回车。设置作用域用 `公式 > 名称管理器` 或 `⌘F3`（Windows `Ctrl+F3`）。

1. 点 **新建**，名称如 Rates，引用位置填 `=Sheet1!$B$2:$B$9`。避开空格和形似单元格地址的名称。

2. 工作簿级名称可跨表使用，工作表级名称在本表内优先于同名工作簿名称。

![相对引用 · 混合引用 · 绝对引用](./assets/sheets-names.svg)

3. 编辑引用时可用 `Fn+F4`（Windows `F4`，视键盘映射而定）切换，或直接输入美元符。`$A2` 固定列，`B$1` 固定行。

4. 从 B2 向 C3 填充 `=$A2*B$1`，会得到 `=$A3*C$1`，只有未锁定的坐标移动。
