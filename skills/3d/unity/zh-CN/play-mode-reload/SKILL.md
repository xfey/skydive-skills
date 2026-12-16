---
name: unity-play-mode-reload
title: "播放模式的域与场景重新加载"
description: "比较反复进入播放模式时的启动耗时与状态重置范围。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Enter Play Mode", "Domain Reload", "Scene Reload", "Editor"]
sources:
  - title: "Unity 6 · 可配置的进入播放模式"
    url: "https://docs.unity3d.com/cn/current/Manual/configurable-enter-play-mode.html"
  - title: "Unity 6 · 编辑器"
    url: "https://docs.unity3d.com/cn/current/Manual/class-EditorManager.html"
---

# 播放模式的域与场景重新加载

**Edit → Project Settings → Editor → Enter Play Mode Settings**

比较反复进入播放模式时的启动耗时与状态重置范围。

- 打开 **When entering play mode**。该选项决定编辑器进入播放模式时执行哪些初始化步骤。

- **Reload Domain and Scene** 重置托管状态并重新创建场景对象。可用默认设置对比多次启动行为。

- **Reload Scene Only** 重建场景对象，保留脚本域。静态值和已注册的事件处理程序可能跨次保留。

![Both 两项重载 · Scene only 保留域 · Domain only 复用场景](./assets/controls.svg)

- **Reload Domain Only** 重置托管状态并跳过完整场景重建。层级庞大时可缩短进入播放模式的时间。

- **Do not reload Domain or Scene** 跳过两项。若计数、事件或初始化表现异常，对比第二次和首次播放。

- 按 **⌘P**（Ctrl+P）进入和退出。选项只控制编辑器迭代，关闭重新加载不会永久保存播放时的场景修改。
