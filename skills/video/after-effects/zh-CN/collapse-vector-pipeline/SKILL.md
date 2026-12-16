---
name: after-effects-collapse-vector-pipeline
title: "连续栅格化与折叠变换：渲染顺序和嵌套空间"
description: "区分矢量层与预合成上小太阳开关的作用，控制清晰度与嵌套三维交互。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["连续栅格化", "折叠变换", "小太阳", "渲染顺序"]
sources:
  - title: "After Effects 合成的预合成、嵌套和预渲染"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
  - title: "在 After Effects 中调整图层属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
  - title: "星美男 AE 公开课 • 39 塌陷开关"
    url: "https://www.lookae.com/xmn-ae/"
---

# 连续栅格化与折叠变换：渲染顺序和嵌套空间

同一枚小太阳在 AI 素材上让矢量重新栅格化，在预合成上合并内外层变换。

1. 在源合成中按 **F4** 显示开关。给导入的 Illustrator 图层开启 **连续栅格化**。形状和文本层本身就连续栅格化。

2. 嵌套源合成。外层缩放超过 **100%** 时，开启 **折叠变换** 可在栅格化前合并内外变换。用完整分辨率观察结果。

![栅格化位置、矢量源、合成先拼合、折叠变换](./assets/diagram.svg)

3. 要让总合成摄像机看到纵深，开启内部图稿层和外部预合成层的三维开关。将内部元素沿 Z 错开，转动外部摄像机。

4. 普通像素层先算蒙版，再算效果、变换。连续栅格化会把变换提前到效果之前。对比推镜两端模糊半径的变化。

5. 若整组效果破坏三维穿插，把摄像机和完整三维场景一起嵌入收尾合成。最后这层关闭折叠变换，再对渲染结果调色。
