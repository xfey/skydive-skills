---
name: unreal-engine-blueprint-debug
title: "蓝图断点、观察值与执行追踪"
description: "在可执行节点暂停，检查指定运行实例的值。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Breakpoint", "Blueprint Debugger", "Watch Values"]
sources:
  - title: "Epic Games · 虚幻引擎中的蓝图调试器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/blueprint-debugger-in-unreal-engine?application_version=5.6"
---

# 蓝图断点、观察值与执行追踪

**工具 → 蓝图调试器 → 在编辑器中运行**

在可执行节点暂停，检查指定运行实例的值。

- 打开蓝图，从工具栏的**调试对象**下拉框选择运行实例。同一类的副本各自拥有状态。

- 选中可执行节点按 **F9** 或右键 → **添加断点**。实心红点表示在节点执行前暂停。

- 右键数据引脚 → **观察此值**。暂停时悬停查看引脚。尚未执行的节点可能没有当前值。

![中断 / 节点前 · 观察 / 引脚值 · 堆栈 / 调用者](./assets/controls.svg)

- 用**单步进入**查看函数，**单步跳过**执行调用，**单步跳出**返回。继续运行直到下一次中断。

- **调用堆栈**显示嵌套调用，**执行追踪**按从新到旧列出节点。禁用断点可保留位置供后续测试。
