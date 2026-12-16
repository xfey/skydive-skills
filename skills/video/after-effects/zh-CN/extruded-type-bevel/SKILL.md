---
name: after-effects-extruded-type-bevel
title: "高级 3D 与 Cinema 4D：文本和形状的凸出与斜面"
description: "在可编辑三维图层上设置凸出深度、斜面样式与孔斜面深度。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["高级 3D", "Cinema 4D", "几何选项", "凸出深度"]
sources:
  - title: "在 After Effects 中挤出文本和形状图层"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-3d-composition/extruding-text-and-shape-layers/extruding-text-shapes.html"
  - title: "使用 CINEMA 4D 合成渲染器创建 3D 文本和徽标"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/cinema-4d-compositions/cinema-4d-composition-renderer.html"
  - title: "星美男 AE 公开课 • 140 C4D 渲染器"
    url: "https://www.lookae.com/xmn-ae/"
---

# 高级 3D 与 Cinema 4D：文本和形状的凸出与斜面

**几何选项** 为可编辑文本与形状轮廓增加厚度。经典 3D 将它们作为平面渲染。

1. 给文本层或形状层开启 **3D 图层**。按 **Cmd+K**（Windows **Ctrl+K**）打开 **合成设置**，在 **3D 渲染器** 中选 **高级 3D** 或 **Cinema 4D**。

2. 展开 **几何选项**，设置 **凸出深度 45**。按 **R**，把 **Y 轴旋转** 设为 **−25°**，露出侧面。

![几何选项、平面、凸出 45 像素、斜面 2 像素](./assets/diagram.svg)

3. **斜面样式** 决定边缘截面。可先选 **凸面**，设 **斜面深度 1–3 像素**。文本层可降低 **孔斜面深度** 来保留狭窄字腔。

4. 选 `图层 > 新建 > 光照`，类型选 **点光**，移至文字侧上方，Z 取负值。关闭 **草稿 3D** 看边缘明暗。

5. 要给成品加发光，把含光照的整个场景嵌入新合成。在外层关闭 **折叠变换**，给渲染后的预合成加 **发光**。
