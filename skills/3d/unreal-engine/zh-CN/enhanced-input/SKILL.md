---
name: unreal-engine-enhanced-input
title: "增强输入动作、映射上下文与触发状态"
description: "将设备按键映射到带类型的蓝图事件，按本地玩家切换映射。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Enhanced Input", "Input Action", "Mapping Context"]
sources:
  - title: "Epic Games · 虚幻引擎中的增强输入"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/enhanced-input-in-unreal-engine?application_version=5.5"
---

# 增强输入动作、映射上下文与触发状态

**内容浏览器 → 添加 → 输入 → 输入动作与输入映射上下文**

将设备按键映射到带类型的蓝图事件，按本地玩家切换映射。

- 按钮的**值类型**选数字，单值用Axis1D，双方向用Axis2D。动作事件提供相应类型的值。

- 打开映射上下文，添加动作并展开按键行。用 **Negate** 反号，**Swizzle Input Axis Values** 将X转到Y。

- 修改器先变换数值，再由触发器判断条件。添加 **Hold** 并设置按住时间阈值以要求持续按压。

![按键 / 修改器 · 上下文 / 优先级 · 触发 / 事件](./assets/controls.svg)

- 在本地玩家控制器的BeginPlay中使用**增强输入本地玩家子系统 → 添加映射上下文**。消耗输入的动作冲突时高优先级优先。

- 添加输入动作事件。Started开始求值，Triggered满足条件，Completed表示触发后结束，Canceled表示未完成即取消。用 Remove Mapping Context 停用整组。
