---
name: unreal-engine-event-dispatchers
title: "事件分发器绑定与监听生命周期"
description: "从单个对象向当前已绑定的监听者广播状态变化。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Event Dispatcher", "Bind Event", "Unbind Event"]
sources:
  - title: "Epic Games · 虚幻引擎事件分发器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/event-dispatchers-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的蓝图接口"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/blueprint-interface-in-unreal-engine?application_version=5.6"
---

# 事件分发器绑定与监听生命周期

**我的蓝图 → 事件分发器 → +**

从单个对象向当前已绑定的监听者广播状态变化。

- 命名分发器。在细节添加指定类型的输入，或用**复制签名自**复用兼容签名。编译所属蓝图。

- 在监听者中从发布实例引用拖出 → **绑定事件到**对应分发器。目标指定具体发布者。

- 从红色事件引脚拖出 → **添加自定义事件**匹配参数。**分配（Assign）**一次创建绑定和事件。

![发布者 / 一次调用 · 绑定 / 多个事件 · 解绑 / 停止监听](./assets/controls.svg)

- 在发布者中使用**调用**并连接参数。调用时执行已绑定处理事件，后绑定者收不到先前广播。

- 切换发布者前用相同处理事件执行**解绑事件**。**解绑所有事件**可能断开该目标上的其他监听者。
