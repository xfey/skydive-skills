---
name: libreoffice-calc-paste-special
title: "选择性粘贴与批量运算"
description: "按需粘贴数值或格式，转置区域，原位合并数值。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "选择性粘贴", "转置", "跳过空白单元格"]
sources:
  - title: "Calc Paste Special"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/pastespecialcalc.html"
  - title: "Formula to Value"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/formula2value.html"
---

# 选择性粘贴与批量运算

复制源区域，在目标处选择`编辑 > 选择性粘贴 > 选择性粘贴`或按 `⌘⇧V`（`Ctrl+Shift+V`）。

1. 取消全部粘贴，分别选择文本、数值、日期或公式。不粘贴格式即可保留目标样式。

2. 选择运算方式，逐格组合复制值与目标值。减法按目标值减源值计算。

![内容 · 运算 · 转置](./assets/calc-paste-special.svg)

3. **跳过空白单元格**保留源空格对应的目标内容。**转置**将行与列互换。

4. 将当前结果固定在原处可选中公式，执行`数据 > 计算 > 公式转换为值`。单元格随之失去引用关系。
