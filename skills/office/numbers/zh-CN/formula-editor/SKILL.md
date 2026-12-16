---
name: numbers-formula-editor
title: "公式编辑器与参数符号"
description: "插入函数、替换引用，并追踪语法错误所指向的单元格。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["公式编辑器", "函数浏览器", "参数", "语法错误"]
sources:
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "使用公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/use-the-formulas-and-functions-help-tana56212d7c/15.4/mac/1.0"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
---

# 公式编辑器与参数符号

插入函数、替换引用，并追踪语法错误所指向的单元格。

1. 选择结果单元格，键入 `=` 打开空白**公式编辑器**。连按公式单元格或按 ⌥Return 可编辑已有表达式。

2. 在右侧**函数浏览器**中搜索并连按函数。必填及可选参数会以符号显示。通过`帮助 > 公式与函数帮助`可查阅定义。

3. 选中符号后拖过单元格、输入常量，或用参数箭头选择模式。替换引用时，先选中旧引用，再点按新单元格。

![打开 → = → 函数浏览器 · 参数 → SUM → A2:A9 · 结束 → Return · Esc → 保存 · 放弃](./assets/diagram.svg)

4. 按 ⌥ 加方向键选择单元格，按 ⌥⇧ 加方向键扩大或缩小引用范围。按 Return 或 Tab 提交，按 Esc 放弃。编辑器打开时，按 ⌃= 会把公式转换为文本。

5. 点按结果单元格内的错误图标阅读信息。若提示中有单元格链接，点按该引用即可跳到出错的输入位置。
