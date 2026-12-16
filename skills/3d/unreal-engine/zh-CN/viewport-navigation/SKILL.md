---
name: unreal-engine-viewport-navigation
title: "视口飞行、环绕与摄像机书签"
description: "在精确构图与远距离导航之间切换，保持场景Actor的位置不变。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Viewport", "Camera Speed", "Bookmarks"]
sources:
  - title: "Epic Games · 虚幻引擎的视口控制方式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/viewport-controls-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 视口工具栏"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/viewport-toolbar?application_version=5.6"
---

# 视口飞行、环绕与摄像机书签

**关卡编辑器 → 透视视口 → 摄像机速度**

在精确构图与远距离导航之间切换，保持场景Actor的位置不变。

- 按住右键转动视角，同时用 W/A/S/D 飞行，Q/E 下降或上升。飞行时滚动滚轮调节移动速度。

- 打开摄像机速度控件设置基础速度。大世界可增大速度标量（Speed Scalar），近距离操作则调低。5.6的基于距离的摄像机速度会按到观察点的距离缩放移速。

- 选中Actor后按 **F** 聚焦。按住 ⌥（Alt）拖动，左键环绕焦点，中键平移，右键推拉。

![F / 环绕焦点 · 右键 + 滚轮 / 调速 · 0–9 / 返回视点](./assets/controls.svg)

- 从视口的**摄像机选项 → 书签 → 设置书签**设置编号视图。快捷键为 **⌘+0–9（Ctrl+0–9）**，单按数字返回。

- 写入已有编号会覆盖该视点。要同时保留两个视角，可切换到分屏布局，分别控制各视口。

- **G** 切换游戏视图并隐藏编辑器辅助标记。**⌘R（Ctrl+R）** 切换活动视口的实时显示。绑定可在编辑器偏好设置 → 键盘快捷键中查看。
