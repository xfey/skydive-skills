---
name: affinity-photo-lut-adjustment-export
title: "加载、推断 LUT 与导出 .cube"
description: "应用颜色变换，从对应的前后图像推断变换，或将调整堆叠导出为 LUT。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["LUT", ".cube", "推断 LUT", "调整", "导出 LUT", "加载 LUT"]
sources:
  - title: "Affinity Photo 2 · LUT 调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_3dLut.html"
  - title: "Affinity Photo 2 · 将自定义调整导出为 LUT"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/export_3dLut.html"
  - title: "Affinity Photo 2 · 应用调整"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Adjustments/adjustment_applying.html"
---

# 加载、推断 LUT 与导出 .cube

应用颜色变换，从对应的前后图像推断变换，或将调整堆叠导出为 LUT。

1. 选择 **图层 > 新建调整图层 > LUT**。单击 **加载 LUT** 选取文件，用图层的 **不透明度** 混合变换结果和输入。

2. 使用 **推断 LUT** 时先打开目标图像。依次选择未调整的参考图和调整后导出的版本。两者尺寸与位置要一致，使对应位置代表相同的源像素。

![加载、推断 LUT 与导出 .cube · 调整 · 导出 LUT · 加载 LUT](./assets/controls.svg)

3. 制作可复用的表时组合全局颜色调整。LUT 将输入颜色映射到输出颜色，无法记录局部蒙版、锐化半径和几何操作的位置关系。

4. 用 **文件 > 导出 LUT**，填写 **标题**，将 **格式** 设为 **.cube**。提高 **质量** 可增加表的复杂度，最后单击 **导出**。
