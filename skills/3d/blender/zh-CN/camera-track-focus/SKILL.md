---
name: blender-camera-track-focus
title: "分离摄像机标准追踪与景深焦点"
description: "用两个空物体分别控制取景和焦点，保持构图完成前后景移焦。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["摄像机", "标准追踪", "景深", "移焦", "空物体"]
sources:
  - title: "Blender 4.5 · 摄像机"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cameras.html"
  - title: "Blender 4.5 · 标准追踪约束"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/tracking/track_to.html"
---

# 分离摄像机标准追踪与景深焦点

让商标保持在画面中央，将清晰区域从前方标签移到后方产品。

1. 在商标位置用 **Shift+A → 空物体 → 纯轴** 添加 **Aim**，复制并命名为 **Focus**。两个空物体均独立于摄像机。
2. 给摄像机添加`物体约束 → 添加物体约束 → 标准追踪`。目标选 **Aim**，**追踪轴 −Z、向上 Y**。机位略斜，避开垂直俯视时的翻转。
3. 摄像机数据中设 **焦距 70 mm**，启用 **景深**，**焦点物体** 选 **Focus**，**光圈** 先试 **2.8**。

![双目标控制 · −Z 指向 Aim · 焦平面](./assets/setup-camera.svg)

4. 第 **1** 帧把 Focus 放到标签上，在 **N** 侧栏悬停 **位置** 按 **I**。第 **32** 帧移到后方产品，再给位置插帧。
5. 保持 Aim 固定，在摄像机渲染视图检查中间帧。沿同一深度平移几乎不会移焦，要让 Focus 沿镜头纵深移动。
6. 标签过快虚化时把光圈值增至 **5.6**。在曲线编辑器把第二个关键帧后移，可放慢移焦。

![焦点转移 · 第 1 帧 · 前景 · 第 32 帧 · 后景](./assets/result-focus.svg)
