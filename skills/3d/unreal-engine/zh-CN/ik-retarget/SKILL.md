---
name: unreal-engine-ik-retarget
title: "IK重定向器映射、姿势对齐与导出"
description: "在关节数量与参考姿势不同的骨架间传递动画。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "IK Retargeter", "Chain Mapping", "Retarget Pose"]
sources:
  - title: "Epic Games · 虚幻引擎中的IK Rig动画重定向"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.4"
  - title: "Epic Games · 虚幻引擎中的IK Rig"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/ik-rig-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · IK重定向器操作堆栈 · 5.6"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.6"
---

# IK重定向器映射、姿势对齐与导出

**内容浏览器 → 添加 → 动画 → IK Rig → IK重定向器**

在关节数量与参考姿势不同的骨架间传递动画。

- 指定源和目标IK Rig资产。确认预览网格体，调整目标网格体偏移以分开预览，不改变导出运动。

- 5.4在**链映射**面板运行自动映射并逐项核对源链。5.6在**操作堆栈（Op Stack）**中选中对应操作，在细节中查看设置。手动修正左右匹配，未使用的链可留空。

- 选择目标**重定向姿势**，新建姿势并进入编辑。旋转对应骨骼对齐A姿势和T姿势，退出姿势编辑后播放。

![映射 / 骨骼链 · 对齐 / 重定向姿势 · 导出 / 动画序列](./assets/controls.svg)

- 从资产浏览器预览动画。分别检查FK旋转传递与IK目标修正，定位扭曲或接触点滑移。单独检查根平移缩放。

- 选择片段 → **导出所选动画**。指定目录和命名选项。生成的动画序列使用目标骨架。
