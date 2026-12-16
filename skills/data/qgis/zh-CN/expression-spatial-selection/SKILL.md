---
name: qgis-expression-spatial-selection
title: "按表达式与空间谓词选择要素"
description: "按属性和位置筛选，通过替换、添加、移除或取交集组合选集。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["按表达式选择要素", "按位置选择", "内含于", "相交", "接触"]
sources:
  - title: "QGIS 3.44 · 属性表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/attribute_table.html#selecting-features"
  - title: "QGIS 3.44 · 矢量选择"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectorselection.html#select-by-location"
---

# 按表达式与空间谓词选择要素

选集记录目标层上的要素 ID，切换活动图层会改变下个命令使用的选集。

1. 按 **⌘F3**（**Ctrl+F3**）打开 **编辑 → 选择 → 按表达式选择要素**。双引号表示字段，单引号表示文本，如 `"type" = 'A' AND "value" IS NOT NULL`。

2. 展开选择按钮菜单。**添加到当前选择集** 取并集，**从当前选择集移除** 扣除匹配项，**过滤当前选择集** 只留已选中的匹配项。

![点与面的关系](./assets/controls.svg)

3. 在 **数据处理 → 工具箱** 搜 **按位置选择**。第一个输入放待选层。点对面时，**内含于** 排除边界点，**相交** 包含边界点。

4. 选 **从当前选择集中选择** 让两项条件同时成立。激活目标层后按 **⇧F6** 只看结果，按 **⌘⇧A**（**Ctrl+Shift+A**）清空本层选择。
