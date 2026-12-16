---
name: acrobat-prepare-form
title: "自动检测、对齐和预览表单字段"
description: "把静态页面转为交互表单，修正误识别的字段类型和位置。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["准备表单", "自动检测表单字段", "对齐", "预览"]
sources:
  - title: "将文档转换为 PDF 表单"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/create-forms/convert-to-forms.html"
  - title: "PDF 表单首选项"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/explore-basics/preferences.html"
  - title: "对齐表单域"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/create-forms/align-fields.html"
---

# 自动检测、对齐和预览表单字段

把静态页面转为交互表单，修正误识别的字段类型和位置。

1. 选`所有工具 > 准备表单 > 选择文件`或**扫描文档**。普通 Acrobat 字段应取消**此文档需要签名**，签署流程会改变可用的字段属性，包括格式和计算选项。

2. 在**创建表单**前设**首选项 > 表单 > 自动检测表单字段**。在**字段 > 选项**中选**高亮显示现有字段**区分控件和印刷线。

![来源 → 横线与标签 · 检测 → 文本字段 · 预览 → 输入和跳位](./assets/prepare-form.svg)

3. 删除误检字段，在**添加表单组件**下选择控件并拖出替代字段。双击字段设**常规 > 名称**及能说明用途的**工具提示**，印刷标签本身无法充当字段说明。

4. 按住 Shift 逐个单击字段，用**对齐**统一边线，或用**垂直分布**在首尾之间均匀分隔。点**预览**试填，再点**编辑**调整边界。
