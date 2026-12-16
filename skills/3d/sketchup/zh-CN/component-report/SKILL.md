---
name: sketchup-component-report
title: "生成报告、分组与数量汇总"
description: "按嵌套层级汇总组件数据，分别保存 CSV 与可复用模板。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["生成报告", "分组依据", "数量", "CSV"]
sources:
  - title: "SketchUp · Generating an Attribute Report"
    url: "https://help.sketchup.com/zh-cn/sketchup/generating-attribute-report"
  - title: "SketchUp · Using SketchUp’s Generate Report Service"
    url: "https://help.sketchup.com/zh-cn/sketchup/generate-report"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/zh-cn/sketchup/inspecting-entity"
---

# 生成报告、分组与数量汇总

**文件 → 生成报告 → 创建新模板**打开报告设置。可选整个模型或当前选区。局部明细表可先选模型分支再打开报告。

- **组件嵌套层级**从根模型的 1 开始。输入 `2` 统计顶层对象，`2-4,6` 统计一段层级及另一级。在**大纲**查看重复子组件所在层级。

- 在**设置列格式**中将**定义名称**放入**分组依据**，将**数量**放入报告属性。共享定义的实例就会合并为一行。

![第 2 级  ·  四个实例 · 按定义名称分组](./assets/controls.svg)

- 要分列变体，可加入材质或尺寸等分组条件。若按唯一实例名分组，可能每个实例各占一行。

- 数值列可设置汇总方式和单位。小计按数量乘以数值计算。父子层级表示同一批部件时，体积不宜重复相加。

- **运行**预览各行。**下载**写出 CSV 数据。**保存到模型**将设置保存到 SKP，**导出**则写出可导入其他模型的 `.grt` 报告模板。
