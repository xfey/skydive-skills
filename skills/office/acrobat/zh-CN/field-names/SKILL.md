---
name: acrobat-field-names
title: "文本字段共享、复选框与单选按钮组"
description: "用字段名称和选项值控制联动、独立选择或互斥输入。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["文本字段", "复选框", "单选按钮", "导出值"]
sources:
  - title: "复制表单字段"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/create-forms/copy-fields.html"
  - title: "字段特定属性"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-properties.html"
---

# 文本字段共享、复选框与单选按钮组

用字段名称和选项值控制联动、独立选择或互斥输入。

1. 在`所有工具 > 准备表单`中双击字段，查看**常规 > 名称**。用 `⌘C`、`⌘V`（Windows `Ctrl+C`、`Ctrl+V`）复制的字段可共享名称和值。独立输入的文本字段需分别命名。

2. 在**选项**为文本设**默认值**供重置使用。**多行**允许换行，**滚动长文本**可能使溢出内容无法打印。要求全部可见时可限制字符数。

![同名文本框 → 同步显示 · 独立复选框 → A + B · 同名单选组 → A 或 B](./assets/field-names.svg)

3. 独立**复选框**使用不同名称。分别设置选中时的**导出值**和默认勾选状态。名称和导出值都相同的副本会联动。

4. 互斥的**单选按钮**共用同一组名，各设不同的**单选按钮选项**。只有同一选项要多处显示时才启用**同时选定具有相同名称和选项的按钮**。
