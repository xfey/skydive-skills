---
name: unity-search-providers
title: "Search 搜索提供程序、筛选与保存查询"
description: "限定场景、项目资源或菜单命令的搜索范围，并复用查询表达式。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Search All", "Hierarchy", "Project", "Queries"]
sources:
  - title: "Unity 6 · Launch and use the Search window"
    url: "https://docs.unity3d.com/cn/current/Manual/search-window-reference.html"
  - title: "Unity 6 · 搜索当前场景"
    url: "https://docs.unity3d.com/cn/current/Manual/search-scene.html"
---

# Search 搜索提供程序、筛选与保存查询

**Edit → Search → Search All** · **⌘K** (Ctrl+K)

限定场景、项目资源或菜单命令的搜索范围，并复用查询表达式。

- 从任意停靠窗口打开搜索。先输入提供程序标记，限定结果来源。

- 用 `h: t:Camera` 查找已打开场景中带 Camera 的游戏对象。追加 `path:Rig` 匹配层级路径片段。

- 用 `p: t:Material` 搜索项目中的材质。加名称片段缩小范围，再打开结果。

![h: t:Camera 场景对象 · p: t:Material 项目资源 · m: Profiler 菜单命令](./assets/controls.svg)

- 用 `m: Profiler` 查找菜单命令。先看完整路径，再按 **Return**（Enter）执行默认操作。

- 右键单击结果查看其他操作。场景结果的 **Select** 会更新层级选择，再到 Scene 按 **F** 聚焦。

- 单击搜索框中的保存图标，从 **Saved Searches** 再次打开。查询会随资源变化重新求值。
