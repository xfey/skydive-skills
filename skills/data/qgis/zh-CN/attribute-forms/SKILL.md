---
name: qgis-attribute-forms
title: "属性表单控件、默认值与约束"
description: "配置录入时的存储值、初值表达式与校验方式。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["控件", "值关系", "限制", "属性表单", "拖放式设计器"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#attributes-form-properties"
  - title: "QGIS 3.44 · 连接与关系"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/joins_relations.html"
---

# 属性表单控件、默认值与约束

控件决定如何录入，约束检查即将保存的值。

1. 打开 **图层属性 → 属性表单**。选 **拖放式设计器**，添加选项卡或组并拖入字段。选中字段后设置 **控件类型**。

2. **值映射** 用固定标签显示存储代码。**值关系** 从另一图层读取键与显示值。**范围** 可设置数值上下限与步长。

![从显示选项到存储值](./assets/controls.svg)

3. 在 **默认值** 输入 `now()` 可记录创建时间。勾选 **更新时应用默认值** 后，要素改变时重新求值，适合记录修改时间。

4. 在 **限制** 中组合 **非空** 与 `"value" >= 0` 等表达式。强制约束不满足时表单无法提交，软约束给出警告并允许录入。
