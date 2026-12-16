---
name: unity-timeline-offsets
title: "Timeline 轨道偏移、剪辑匹配与外推"
description: "对齐剪辑切点的根节点轨迹，指定空隙中的动画来源。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["镜头序列", "Animation Track", "Track Offsets", "Match Offsets", "Extrapolation"]
sources:
  - title: "Timeline 1.8 · Animation track properties"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/insp-trk-anim.html"
  - title: "Timeline 1.8 · Match clip offsets"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/clip-match.html"
  - title: "Timeline 1.8 · Set Gap Extrapolation"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/clip-gap-extrap.html"
---

# Timeline 轨道偏移、剪辑匹配与外推

**Window → Sequencing → Timeline → Animation Track**

对齐剪辑切点的根节点轨迹，指定空隙中的动画来源。

- 选择轨道头，在检视面板查看 **Track Offsets**。单击剪辑本体可调整单段偏移。

- **Apply Transform Offsets** 以指定位置与旋转为起点。**Apply Scene Offsets** 相对绑定对象当前场景姿势开始。

- 轨道 **Default Offset Match Fields** 只选择需要匹配的轴，排除有意保留的高度或朝向变化。

![Match 根节点对齐 · Blend 重叠混合 · Hold 填补间隙](./assets/controls.svg)

- 右键后段选 **Match Offsets to Previous Clip**，对比后段开头与前段末尾再叠放。

- 同轨重叠可混合权重。若有空隙，查看前段 **Post-Extrapolate** 及后段 **Pre-Extrapolate**。

- **Hold** 保持端点，**Loop** 重复，**Ping Pong** 往返。将前段后外推设 **None**，让后段前外推填补空隙。
