---
name: acrobat-choice-fields
title: "下拉列表标签、导出值与列表框多选"
description: "将可见项目关联到固定代码，并设置选项变更何时触发关联字段更新。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["下拉列表", "列表框", "导出值", "多项选择"]
sources:
  - title: "字段特定属性"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-properties.html"
  - title: "字段格式设置选项"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-formatting.html"
---

# 下拉列表标签、导出值与列表框多选

将可见项目关联到固定代码，并设置选项变更何时触发关联字段更新。

1. 在`所有工具 > 准备表单`添加**下拉列表**或**列表框**，双击打开**选项**。输入可见的**项目**和单独的**导出值**，每对输入后点**添加**。

2. 导出值留空时会采用项目文字。多语言标签宜配固定代码。用**向上**和**向下**调整**项目列表**，也可用**排序项目**自动排列。

![项目 → 加急 · 导出值 → EX · 多项选择 → EX + AM](./assets/choice-fields.svg)

3. 下拉列表的**允许用户输入自定文本**接受列表外的值。列表框的**多项选择**可保留多个项目，按单个代码编写的脚本需处理这种差异。

4. 勾选**立即提交选定的值**可让关联计算随点击更新。否则通常在焦点移出时提交。用**预览**观察关联值。
