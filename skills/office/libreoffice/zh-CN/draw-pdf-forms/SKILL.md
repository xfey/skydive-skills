---
name: libreoffice-draw-pdf-forms
title: "表单控件与可填写 PDF"
description: "在 Draw 中设置交互字段，在导出时保留填写功能。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "表单控件", "编辑模式", "PDF 表单"]
sources:
  - title: "表单控件"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/02/01170000.html"
  - title: "控件属性"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/02/01170100.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_general.html"
---

# 表单控件与可填写 PDF

在 Draw 打开`视图 > 工具栏 > 表单控件`，启用`工具 > 表单 > 编辑模式`。

1. 从表单控件中选文本框、复选框或列表框，拖出边界。普通绘图文字仍为静态内容。

2. 右击打开**控件属性**，设置独立名称、默认值与制表顺序。列表控件还需定义选项。

![编辑模式 · 属性 · PDF 表单](./assets/draw-pdf-forms.svg)

3. 关闭编辑模式可输入或选择数值。重新启用即可移动控件或修改属性。

4. 用`文件 > 导出为 > 导出为 PDF`并启用**创建 PDF 表单**。若不希望共用数值，应避免重名字段。
