---
name: unity-sub-state-machines
title: "动画器子状态机与进出路径"
description: "将状态分组，保留条件入口与父级退出路径。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Animator", "Sub-State Machine", "Entry", "Exit", "Any State"]
sources:
  - title: "Unity 6 · 子状态机"
    url: "https://docs.unity3d.com/cn/current/Manual/NestedStateMachines.html"
  - title: "Unity 6 · 状态机过渡"
    url: "https://docs.unity3d.com/cn/current/Manual/StateMachineTransitions.html"
---

# 动画器子状态机与进出路径

**Animator → right-click canvas → Create Sub-State Machine**

将状态分组，保留条件入口与父级退出路径。

- 命名后双击进入，通过图上方面包屑返回父级。

- 将剪辑拖入内部画布。右键状态，通过 **Set as Layer Default State** 设置橙色默认项。

- 右键 **Entry → Make Transition** 选择状态，选中路径添加参数条件。未匹配时使用默认状态。

![Entry 条件分支 · Sub-State 内部状态 · Exit 父级路径](./assets/controls.svg)

- 从父级状态创建到该组的过渡。选状态机则评估 Entry 规则，指定子状态则直接进入。

- 内层状态连到 **Exit**，父级创建从子状态机引出的过渡。父级条件决定外部去向。

- 共享中断用层根级 **Any State** 过渡。持续条件导致目标重复重启时关闭 **Can Transition To Self**。
