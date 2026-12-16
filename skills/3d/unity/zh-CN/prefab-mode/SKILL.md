---
name: unity-prefab-mode
title: "预制件模式的单独编辑与上下文编辑"
description: "对照周围环境编辑预制件资源，预览实例差异。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Prefab Mode", "Context", "Auto Save"]
sources:
  - title: "Unity 6 · 在预制件模式下编辑预制件"
    url: "https://docs.unity3d.com/cn/current/Manual/EditingInPrefabMode.html"
  - title: "Unity 6 · 创建预制件"
    url: "https://docs.unity3d.com/cn/current/Manual/CreatingPrefabs.html"
---

# 预制件模式的单独编辑与上下文编辑

**Project → Prefab → Open**

对照周围环境编辑预制件资源，预览实例差异。

- 双击资源单独编辑，层级窗口切到预制件内容。

- 单击场景实例右侧箭头或 **Inspector → Open** 在上下文中编辑。按住 **Option**（Alt）单击则单独打开。

- 周围场景处于锁定状态。**Context** 可选 **Normal** 原色、**Gray** 灰显或 **Hidden** 隐藏环境。

![Isolation 仅资源 · Gray 环境灰显锁定 · Hidden 隐藏环境](./assets/controls.svg)

- 打开 **Show Overrides** 预览实例覆盖值，关闭后才能编辑这些属性的资源原值。

- 打开 **Auto Save** 后修改会随编辑传播。关闭后用 **⌘S**（Ctrl+S）集中保存，减少耗时更新。

- 用面包屑从嵌套资源返回上层，或单击层级窗口后退箭头退出。各实例保留自身覆盖。
