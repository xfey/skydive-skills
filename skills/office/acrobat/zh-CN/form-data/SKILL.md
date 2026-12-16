---
name: acrobat-form-data
title: "重置、导出与导入表单数据"
description: "独立交换表单值，并配置只重置指定字段的按钮。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["重置表单", "导入数据", "FDF", "XFDF", "XML"]
sources:
  - title: "收集和管理 PDF 表单数据"
    url: "https://helpx.adobe.com/cn/acrobat/using/collecting-pdf-form-data.html"
  - title: "表单字段常规设置"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-settings.html"
  - title: "添加和测试条形码字段"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/insert-barcodes/add-barcode-fields.html"
---

# 重置、导出与导入表单数据

独立交换表单值，并配置只重置指定字段的按钮。

1. 选`所有工具 > 准备表单 > 选项 > 导出数据`，选择 FDF、基于 XML 的 XFDF、XML 或 TXT。清除前先保存数据。复用值时目标表单的字段名需匹配。

2. 可用时选**更多 > 清除表单**恢复默认值。要制作重置按钮，添加按钮后打开**属性 > 操作**。**选择触发器**设为**鼠标上移**，**选择操作**设为**重置表单**。

![导出 → Qty → 3 · 重置为默认值 → Qty → 1 · 导入 → Qty → 3](./assets/form-data.svg)

3. 点**添加**，勾选要重置的字段，排除需保留的识别码。默认值可包含已选复选框或初始文字，重置后仍可能有可见值。

4. 回到**选项 > 导入数据**，选匹配的格式并打开数据文件。导入值覆盖对应字段。导入空白字段不会自动清除原值。传入记录缺少字段或字段留空时，先清除旧值。
