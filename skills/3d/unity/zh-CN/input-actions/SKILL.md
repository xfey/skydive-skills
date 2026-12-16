---
name: unity-input-actions
title: "输入动作资源、组合绑定与控制方案"
description: "按上下文组织输入，组合方向键并按设备方案筛选绑定。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Input System", "Action Maps", "Bindings", "Control Schemes"]
sources:
  - title: "Input System 1.11 · Configuring Input"
    url: "https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/ActionsEditor.html"
  - title: "Input System 1.11 · Project-Wide Actions"
    url: "https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/ProjectWideActions.html"
  - title: "Input System 1.11 · Input Bindings"
    url: "https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/ActionBindings.html"
---

# 输入动作资源、组合绑定与控制方案

**Edit → Project Settings → Input System Package**

按上下文组织输入，组合方向键并按设备方案筛选绑定。

- 安装 Input System 后在此创建或指定项目级动作。双击独立 **.inputactions** 资源可单独编辑。

- 用 **Action Maps → +** 分隔界面与移动等上下文。选中映射后在中栏添加动作。

- 按键选 **Button**，需在多个控件间择一的连续值选 **Value**，接收多个绑定控件变化用 **Pass Through**。

![Map 动作上下文 · Vector2 组合按键 · Scheme 设备组](./assets/controls.svg)

- 对 **Value → Vector2** 用动作旁的 **+ → Add 2D Vector Composite**。展开四个方向，分别通过 **Path → Listen** 录入按键。

- 把摇杆另行绑定到同一动作。**Processors** 如 Stick Deadzone 处理数值，**Interactions** 如 Hold 改变触发条件。

- 创建 **Control Schemes**，设置必需设备并分配绑定组。关闭自动保存时点 **Save Asset**。方案过滤会隐藏其他绑定。
