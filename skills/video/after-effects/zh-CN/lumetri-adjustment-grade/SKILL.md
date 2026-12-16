---
name: after-effects-lumetri-adjustment-grade
title: "调整图层：Lumetri 颜色曲线与作用范围"
description: "区分单层校色与整体调色，用曲线控制点限定色相范围。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Lumetri 颜色", "调整图层", "色相与饱和度", "调色"]
sources:
  - title: "在 After Effects 中使用颜色校正效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/adjust-colors/work-with-color-correction-effects/color-correction-effects.html"
  - title: "在 After Effects 中创建图层"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/create-layers/creating-layers.html"
  - title: "星美男 AE 公开课 • 101 Lumetri 颜色"
    url: "https://www.lookae.com/xmn-ae/"
---

# 调整图层：Lumetri 颜色曲线与作用范围

调整图层处理其下方可见图层的合成结果。上方图层不受该调整图层的效果影响。

1. 对偏色素材分别加 `效果 > 颜色校正 > Lumetri 颜色`。在 **基本校正** 匹配切点两侧的曝光与白平衡。

2. 按 **Option+Cmd+Y**（Windows **Ctrl+Alt+Y**）执行 `图层 > 新建 > 调整图层`，放在需要调色的图层上方。用 **Option+[** 和 **Option+]**（Windows **Alt+[** 和 **Alt+]**）将入点和出点修剪到当前时间。

![图层顺序、不受影响的图层、调整图层、素材](./assets/diagram.svg)

3. 给调整图层加 **Lumetri 颜色**。在 **曲线 > 色相饱和度曲线 > 色相与饱和度** 中用吸管选取目标色相，生成三个控制点。

4. 上下拖动中心点可增减饱和度，移动两侧点可扩大或缩小作用范围。需要改变色相时改用 **色相与色相**。

5. 只改局部时在调整层画蒙版，按 **F** 加羽化。降低图层 **不透明度（T）** 可减弱整体调色力度。
