---
name: unreal-engine-pilot-actor
title: "通过视口操控Actor"
description: "透过摄像机构图，或沿光源朝向调整其位置。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Pilot Actor", "Camera View", "Realtime"]
sources:
  - title: "Epic Games · 视口工具栏"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/viewport-toolbar?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的过场动画摄像机"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-cameras-in-unreal-engine?application_version=5.5"
---

# 通过视口操控Actor

**关卡视口 → 摄像机选项 → 操控所选Actor（Pilot）**

透过摄像机构图，或沿光源朝向调整其位置。

- 选中Actor，按 **⇧⌘P（Ctrl+Shift+P）** 切换操控。视口操控标记显示绑定的Actor名称。

- 按住右键配合 W/A/S/D 飞行。导航会回写Actor的位置和旋转，可在**细节 → 变换**中查看。

- 操控摄像机时，在操控控件中切换**准确摄像机视图（Exact Camera View）**，查看摄像机设置与宽高比约束。

![操控 / 绑定视图 · 飞行 / 写入变换 · 停止 / 保留姿态](./assets/controls.svg)

- 若Sequencer已把视口锁定到摄像机切换轨道，先解除锁定再调整其他Actor。自动打帧可记录绑定轨道上的改动。

- 点击**停止操控Actor**，Actor保留当前变换。选中摄像机后也可利用画中画预览，在编辑器中自由导航。
