---
name: unreal-engine-bone-blending
title: "按骨骼分层混合与蒙太奇插槽"
description: "将插槽动画限制在骨骼分支内，其他区域保留基础姿势。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Layered Blend per Bone", "Slot", "Branch Filter"]
sources:
  - title: "Epic Games · 使用虚幻引擎分层动画"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/using-layered-animations-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的动画蒙太奇编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animation-montage-editor-in-unreal-engine?application_version=5.6"
---

# 按骨骼分层混合与蒙太奇插槽

**动画蓝图 → 动画图表 → Layered blend per bone（按骨骼分层混合）**

将插槽动画限制在骨骼分支内，其他区域保留基础姿势。

- 用**保存缓存姿势**缓存状态机输出。将使用缓存姿势节点接到**基础姿势**。

- 同一缓存姿势经 **Slot** 接到 **Blend Poses 0**。插槽名与蒙太奇一致。混合结果连接输出姿势。

- 混合模式设为**分支筛选器**。在图层设置 → 0 → 分支筛选器下添加受影响子树的首个骨骼。

![缓存姿势 / 分流 · 分支 / 后代 · 插槽 / 叠加](./assets/controls.svg)

- **混合深度**为1时分支立即取得完整权重。较大正值沿后代逐渐增加。**混合权重**缩放整层。

- 父骨骼旋转造成边界扭曲时试用**网格体空间旋转混合**。后续姿势输入可覆盖重叠骨骼上的先前输入。
