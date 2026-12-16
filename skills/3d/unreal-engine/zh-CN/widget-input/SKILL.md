---
name: unreal-engine-widget-input
title: "控件创建、输入模式与焦点恢复"
description: "显示控件蓝图，分配键盘输入，并在关闭时恢复游戏控制。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Create Widget", "Add to Viewport", "Set Input Mode", "Remove from Parent"]
sources:
  - title: "Epic Games · 创建虚幻引擎控件"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-widgets-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中使用事件来驱动UI的更新"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/driving-ui-updates-with-events-in-unreal-engine?application_version=5.6"
---

# 控件创建、输入模式与焦点恢复

**玩家控制器蓝图 → 事件图表 → 创建控件（Create Widget）**

显示控件蓝图，分配键盘输入，并在关闭时恢复游戏控制。

- **类**选择控件蓝图，**所属玩家**连接本地控制器。把返回值提升为变量，供更新和移除使用。

- 对实例调用 **Add to Viewport**。其Z顺序比较顶层控件。分屏可用 **Add to Player Screen** 限制在所属玩家区域内。

- 选 **Set Input Mode Game and UI** 让界面优先处理输入，或用UI Only独占导航。将焦点指定给可聚焦控件，按需显示鼠标光标。

![创建 / 实例 · 视口 / Z顺序 · 输入 / 界面或游戏](./assets/controls.svg)

- 在设计器选择按钮 → 细节 → 事件 → **点击时（On Clicked）**。用生成的图表事件更新属性或通知已绑定的监听者。

- 对保存的控件调用 **Remove from Parent**。返回游戏操作时恢复 **Set Input Mode Game Only** 及原来的光标设置。
