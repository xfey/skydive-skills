---
name: libreoffice-calc-audit
title: "侦探追踪与重新计算"
description: "追踪公式依赖关系，区分常规重算和强制重算。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "侦探", "追踪引用单元格", "强制重新计算"]
sources:
  - title: "侦探"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/06030000.html"
  - title: "重新计算"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/06080000.html"
  - title: "Recalculate hard"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/recalculate_hard.html"
---

# 侦探追踪与重新计算

选中公式，打开`工具 > 侦探`。箭头从输入单元格指向使用该输入的结果。

1. **追踪引用单元格**显示输入，重复使用可再追踪一级。**追踪从属单元格**从变化的数值向外追踪。

2. 对错误结果使用**追踪错误**定位来源。移除所有追踪箭头不会改变公式。

![引用单元格 · 公式 · 从属单元格](./assets/calc-audit.svg)

3. 检查`数据 > 计算 > 自动计算`。关闭后更改输入可能仍显示旧结果，按 `F9` 可重新计算。

4. 用 `⌘⇧F9`（`Ctrl+Shift+F9`）**强制重新计算**全部公式，即使依赖项看似没有变化。
