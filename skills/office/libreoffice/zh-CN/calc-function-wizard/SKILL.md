---
name: libreoffice-calc-function-wizard
title: "函数向导与嵌套参数"
description: "用区域选择器组合表达式，查看中间结果。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "函数向导", "嵌套函数", "参数"]
sources:
  - title: "函数向导"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/04060000.html"
  - title: "输入公式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/formula_enter.html"
  - title: "地址和引用，绝对和相对"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/relativ_absolut_ref.html"
---

# 函数向导与嵌套参数

选中输出格，按 `⌘F2`（`Ctrl+F2`）打开`插入 > 函数`。修改已有公式时，把光标置于待编辑函数内部。

1. 按名称搜索或按类别筛选。选择函数查看参数顺序与说明，再进入参数输入栏。

2. 收起区域输入栏后可直接在表内选取单元格，再展开继续输入参数。

![函数 · 区域 · 结构](./assets/calc-function-wizard.svg)

3. 点击参数旁的函数按钮可在该位置嵌入函数。结构视图会列出外层函数及其子项。

4. 对照当前函数结果与完整公式结果，定位异常值后确认公式。
