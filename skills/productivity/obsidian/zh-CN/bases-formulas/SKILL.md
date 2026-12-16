---
name: obsidian-bases-formulas
title: "数据库公式与计算属性"
description: "组合笔记属性和文件元数据，引用其他公式并避免除零。"
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据库", "添加公式", "计算属性"]
sources:
  - title: "Obsidian 帮助 · 公式"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%85%AC%E5%BC%8F.md"
  - title: "Obsidian 帮助 · 函数"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%87%BD%E6%95%B0.md"
  - title: "Obsidian 帮助 · Bases 语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/Bases%20%E8%AF%AD%E6%B3%95.md"
---

# 数据库公式与计算属性

公式逐个文件计算。输入变化后结果自动更新，无需在笔记中增加 YAML 字段。

1. 启用`设置 > 核心插件 > 数据库`。从工具栏进入`属性 > 添加公式`。命名后在**公式**输入表达式，开头无需等号。

2. `note.count` 引用笔记属性，含空格时写 `note["field name"]`。`file.size` 以字节计。新建名为 `kib` 的公式，输入 `file.size / 1024`。

![从文件元数据到取整结果](./assets/bases-formulas.svg)

3. 关闭对话框，在**属性**中显示该字段。在另一表达式中用 `formula.kib` 引用结果，避免循环引用。

4. 数字属性可用 `if(total > 0, count / total, 0)`。保留数字类型便于排序。要改变计算结果，请编辑源字段。
