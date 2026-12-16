---
name: unreal-engine-sequence-bindings
title: "关卡序列绑定与Actor生命周期"
description: "为已有Actor制作动画，或让Sequencer管理临时Actor。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "Level Sequence", "Possessable", "Spawnable"]
sources:
  - title: "Epic Games · 虚幻引擎过场动画Actor轨道"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-actor-tracks-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 在虚幻引擎中生成临时Actor"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/spawn-temporary-actors-in-unreal-engine-cinematics?application_version=5.5"
---

# 关卡序列绑定与Actor生命周期

**关卡编辑器 → 过场动画 → 添加关卡序列 → 保存**

为已有Actor制作动画，或让Sequencer管理临时Actor。

- 打开关卡序列资产编辑时间轴。关卡中的关卡序列Actor指向该资产，并保存**自动播放**等播放设置。

- 把大纲视图中的Actor拖入Sequencer。该**可持有对象（Possessable）**引用已有Actor。展开绑定添加组件或属性轨道。

- 将兼容资产从内容浏览器拖入Sequencer创建**可生成对象（Spawnable）**。闪电标志表示序列负责生成，可在生成轨道上打帧控制存续时间。

![持有 / 已有对象 · 生成 / 关键帧控制 · 播放 / 生效范围](./assets/controls.svg)

- 右键点击绑定 → **转换为可生成对象**会转移所有权并移除原关卡Actor。**转换为可持有对象**会创建常驻Actor。

- 若绑定变红，在关卡中选择替代Actor，对绑定使用**指定Actor**。检查名称有变化的组件轨道。
