---
name: unreal-engine-montage-notifies
title: "蒙太奇分段、播放插槽与动画通知"
description: "组织可复用动画分段，区分瞬时事件与持续事件。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Anim Montage", "Sections", "Anim Notify", "Notify State"]
sources:
  - title: "Epic Games · 虚幻引擎中的动画蒙太奇编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animation-montage-editor-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的动画通知"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animation-notifies-in-unreal-engine?application_version=5.6"
---

# 蒙太奇分段、播放插槽与动画通知

**内容浏览器 → 右键动画序列 → 创建 → 创建动画蒙太奇**

组织可复用动画分段，区分瞬时事件与持续事件。

- 在蒙太奇编辑器把兼容序列拖入插槽轨道。修剪各片段并调整播放速率。选择动画图表中使用的插槽。

- 右键分段轨道 → **新建蒙太奇分段**。在**蒙太奇分段**中设置下一段关联。连回本段可循环。

- 对骨骼网格体组件调用 **Play Montage**。起始分段指定入口，混入与混出控制过渡时长。

![片段 / 动画 · 分段 / 跳转 · 通知状态 / 时长](./assets/controls.svg)

- 右键通知行 → **添加通知**产生单次事件。**添加通知状态**创建含开始、更新、结束的区间。拖动边缘设置时长。

- 要使用 Play Montage 的 On Notify Begin/End 输出，选择**蒙太奇通知**或**蒙太奇通知窗口**。普通骨架通知在动画蓝图内处理。
