---
name: blender-bake-action-visual-keying
title: "烘焙动作的可视插帧、帧步长与约束清除"
description: "将物体或姿态的求值变换采样到动作，避免约束重复作用。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["烘焙动作", "可视插帧", "约束", "姿态"]
sources:
  - title: "Blender 4.5 · 编辑片段"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/nla/editing/strip.html"
  - title: "Blender 5.0 · 编辑片段"
    url: "https://docs.blender.org/manual/zh-hans/5.0/editors/nla/editing/strip.html"
  - title: "Blender 4.5 · 动作"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/actions.html"
---

# 烘焙动作的可视插帧、帧步长与约束清除

烘焙采样驱动器、父级和约束求值后的运动，为所选通道生成变换曲线。

- 物体模式选物体，姿态模式选受驱动骨骼。用 **物体 → 动画 → 烘焙动作** 或 **F3** 搜 **烘焙动作**。非线性动画编辑器中用 **片段 → 烘焙动作**。

- 指定起止帧，**帧步长 1** 逐帧采样。步长 2 将密度减半，可能遗漏帧间短促变化。

- 骨骼通道选 **姿态**，物体变换选 **物体**。**仅选中的骨骼** 限制姿态烘焙范围。有拉伸或父级缩放时包含缩放通道。

![同一求值运动的采样](./assets/controls.svg)

- 受约束运动启用 **可视插帧**。**清除约束** 会移除烘焙目标的约束。要保留可编辑的程序化设置时，在副本上烘焙。

- 需要独立物体运动时配合可视插帧启用 **清除父级**。关闭覆盖当前动作以另建动作。保留约束时停用它，避免重复作用。
