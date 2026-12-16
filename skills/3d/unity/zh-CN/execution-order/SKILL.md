---
name: unity-execution-order
title: "脚本执行顺序优先级与事件阶段"
description: "在各事件阶段排列已有组件类型，理解同优先级下的顺序限制。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Project Settings", "Script Execution Order", "Default Time"]
sources:
  - title: "Unity 6 · Script execution order"
    url: "https://docs.unity3d.com/cn/current/Manual/script-execution-order.html"
  - title: "Unity 6 · 事件函数的执行顺序"
    url: "https://docs.unity3d.com/cn/current/Manual/execution-order.html"
---

# 脚本执行顺序优先级与事件阶段

**Edit → Project Settings → Script Execution Order**

在各事件阶段排列已有组件类型，理解同优先级下的顺序限制。

- 点 **+** 选择已有 MonoBehaviour 类，或将 Project 中的脚本资源拖到列表。

- 顺序设置作用于该类的所有实例，无法对使用同一类的两个游戏对象分别排序。

- 拖动条目到 **Default Time** 前后，或编辑整数。负值早于默认零，正值晚于零。

![−100 提前 · 0 默认 · +100 延后](./assets/controls.svg)

- 数值只表示相对次序，不产生时间延迟。−100 与 −10 之间可插入其他类。

- Unity 在每个事件类别中分别排序。活动对象的 Update 即使优先，仍属于 Update 阶段，不能提前到初始化之前。

- 相同数值之间没有固定顺序。用 **Apply** 保存。移除条目会取消编辑器覆盖，恢复该类默认值。
