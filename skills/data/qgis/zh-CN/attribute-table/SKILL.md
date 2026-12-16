---
name: qgis-attribute-table
title: "属性表过滤、表单视图与多编辑"
description: "切换行范围，用一张表单批量更新所选要素的多个属性。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["表视图", "表单视图", "多编辑", "高级过滤（表达式）", "显示所有要素"]
sources:
  - title: "QGIS 3.44 · 属性表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/attribute_table.html"
---

# 属性表过滤、表单视图与多编辑

表视图按列比较多条记录，表单视图用图层配置的控件呈现单条记录。

1. 按 **F6** 打开属性表，**⇧F6** 只看选中要素，**⌘F6**（**Ctrl+F6**）看可见要素。右下角按钮在表视图与表单视图间切换。

2. 在左下角选 **高级过滤（表达式）**。切回 **显示所有要素** 解除行限制。通过行标题明确选中目标记录。

![行集与可编辑字段](./assets/controls.svg)

3. 属性表获得焦点时按 **⌘F**（**Ctrl+F**）切到搜索表单查找记录。焦点在主窗口时，同一快捷键打开图层的提供程序过滤。

4. 在表中按 **⌘E**（**Ctrl+E**）切换编辑模式，点 **切换多编辑模式**。混合值标记说明各记录的原值不同。只修改要统一赋值的字段。

5. 更换选集前先应用表单修改，再保存图层编辑。多编辑适用于自动生成和拖放设计的表单，自定义 UI 表单不支持。
