---
name: unity-build-profiles
title: "Unity 6 构建配置文件、场景顺序与覆盖"
description: "分离目标配置、覆盖共享场景列表并确认构建的启动场景。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Build Profiles", "Scene List", "Switch Profile", "Development Build"]
sources:
  - title: "Unity 6 · 创建构建配置文件"
    url: "https://docs.unity3d.com/cn/current/Manual/create-build-profile.html"
  - title: "Unity 6 · 管理构建中的场景"
    url: "https://docs.unity3d.com/cn/current/Manual/build-profile-scene-list.html"
  - title: "Unity 6 · 构建配置文件窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/build-profiles-reference.html"
---

# Unity 6 构建配置文件、场景顺序与覆盖

**File → Build Profiles → Add Build Profile**

分离目标配置、覆盖共享场景列表并确认构建的启动场景。

- 在平台浏览器选择目标。缺少模块时用 **Install with Unity Hub** 找到对应平台支持。

- 选择 **Add Build Profile** 并命名资源。**Switch Profile** 切换 Active 标记，可能触发平台资源重新导入。

- 打开 **Platforms → Scene List**。拖入场景资源或用 **Add Open Scenes**。拖行排序，首个勾选场景以索引 0 启动。

![Profile 活动目标 · Scene List 首个启用项为 0 · Build 播放器产物](./assets/controls.svg)

- 取消勾选保留行但排除构建。**Remove Selection** 移除列表条目，仍保留资源。

- 在配置中开启 **Override Global Scene List** 使用独立列表。用 **Player Settings Overrides → Customize player settings** 自定义播放器设置。

- 在活动配置选 **Build** 仅输出，或 **Build And Run** 构建并启动。开发构建与分析选项可放在独立诊断配置中。
