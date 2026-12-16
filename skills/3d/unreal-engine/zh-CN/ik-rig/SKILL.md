---
name: unreal-engine-ik-rig
title: "IK Rig链、重定向根骨骼与目标"
description: "划分功能骨骼链并设置末端目标以复用动作。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "IK Rig", "Retarget Root", "IK Goals"]
sources:
  - title: "Epic Games · 虚幻引擎中的IK Rig"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/ik-rig-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 虚幻引擎中的IK Rig动画重定向"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.4"
---

# IK Rig链、重定向根骨骼与目标

**内容浏览器 → 添加 → 动画 → IK Rig**

划分功能骨骼链并设置末端目标以复用动作。

- 选择骨骼网格体并打开绑定。检查**层级**，确认预览骨骼网格体的骨骼布局。

- 右键点击骨盆或对应运动中心 → **设置重定向根骨骼**。源、目标绑定都指定相应骨骼以按比例传递运动。

- 选择连续骨骼 → 右键 → **从所选骨骼新建重定向链**。对应链使用一致名称。起止骨骼确定范围，两端骨骼数可不同。

![层级 / 根骨骼 · 链 / 起点到终点 · 目标 / 末端](./assets/controls.svg)

- 需要IK修正时右键末端骨骼 → **新建IK目标**。在解算器堆栈添加兼容解算器，设置根骨骼与目标连接。

- 在 **IK重定向**中为对应链指定目标。预览中移动目标。多个解算器影响同一骨骼时需注意解算顺序。
