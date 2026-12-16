---
name: pages-table-formulas
title: "公式编辑器与固定单元格引用"
description: "构建区域表达式，复制公式时固定行、列或两者。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["公式编辑器", "SUM", "保留行", "保留列"]
sources:
  - title: "在 Mac 上的 Pages 文稿中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tana41710df7/15.2/mac/1.0"
  - title: "Mac 上 Pages 文稿的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tanc0ffef022/15.1/mac/1.0"
---

# 公式编辑器与固定单元格引用

构建区域表达式，复制公式时固定行、列或两者。

1. 点按结果单元格并输入 `=` 打开公式编辑器。若单元格已有公式，连按可编辑表达式，避免直接覆盖。

2. 输入 `=SUM(B2:B6)`，或从函数浏览器选函数并拖过参数区域。点按单元格地址可替换引用，无需重输整个表达式。

3. 点按引用符号上的三角形，选取“保留行”或“保留列”。美元符号表示该坐标固定。两项同时选中可锁定整个地址。

![相对引用（右移下移各一格），保留列（列固定为 B），同时保留（固定地址）](./assets/diagram.svg)

4. 在编辑器内选中引用后，⌘K 与 ⇧⌘K 可向前或向后循环切换引用模式。区域两端可分别设置保留方式。

5. 按 Return 或 Tab 提交，Esc 放弃。点按语法错误图标查看信息。若错误来自其他单元格，点按信息中的地址可定位该输入。
