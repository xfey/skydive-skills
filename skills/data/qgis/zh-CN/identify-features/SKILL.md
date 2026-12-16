---
name: qgis-identify-features
title: "跨重叠图层识别要素"
description: "选择响应地图点击的图层，对照几何派生值与存储属性。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["当前图层", "至第一个停止", "从上往下", "识别要素", "识别结果"]
sources:
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html#identify"
  - title: "QGIS 3.44 · 属性表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/attribute_table.html#exploring-features-attributes-through-the-identify-tool"
---

# 跨重叠图层识别要素

识别工具报告指针下的要素和栅格像元，原有选择集可保持不变。

1. 按 **⌘⇧I**（**Ctrl+Shift+I**）执行 **视图 → 识别要素** 并点击地图。在 **识别结果** 的模式选择器设置范围。

2. **当前图层** 使用图层面板选中的图层。**从上往下，至第一个停止** 返回首个命中图层的结果，上方栅格可能先于矢量响应。

![同一位置的识别范围](./assets/controls.svg)

3. **从上往下** 收集各层命中项。**图层选择** 在点击处列出候选菜单。工程属性中禁止识别的图层会跳过。

4. 在结果树展开图层和要素。将实体字段与派生长度、面积及显示单位对照。栅格结果可查看点击像元的各波段值。
