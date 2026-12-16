---
name: unity-blend-trees
title: "混合树阈值与二维运动分布"
description: "将运动分布在数轴或双参数平面，预览插值权重。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Blend Tree", "1D", "2D Freeform Directional", "Cartesian"]
sources:
  - title: "Unity 6 · 1D 混合"
    url: "https://docs.unity3d.com/cn/current/Manual/BlendTree-1DBlending.html"
  - title: "Unity 6 · 2D 混合"
    url: "https://docs.unity3d.com/cn/current/Manual/BlendTree-2DBlending.html"
---

# 混合树阈值与二维运动分布

**Animator → Create State → From New Blend Tree**

将运动分布在数轴或双参数平面，预览插值权重。

- 双击状态选混合树节点。在 Animator 创建 Float 参数，再在检视面板选择。

- **1D** 用 **+ → Add Motion Field** 逐个添加剪辑。关闭 **Automate Thresholds** 手填阈值，或按剪辑速度计算。

- 输入 3 介于阈值 2 与 6 时，高端运动权重为 (3−2)/(6−2) = 25%。区间外使用端点运动。

![1D 阈值 · Directional 方向与速度 · Cartesian 独立双参数](./assets/controls.svg)

- **2D Simple Directional** 适合每方向一个动作。**2D Freeform Directional** 可在同一方向放多档速度，需在 (0,0) 放一个中心动作。

- 不同量纲如速度与转速用 **2D Freeform Cartesian**。填写 Pos X/Y，或用 **Compute Positions** 从匹配的根运动计算。

- 拖红色预览点查看邻近权重。用 **Cycle Offset** 对齐循环接触相位，减少滑动。
