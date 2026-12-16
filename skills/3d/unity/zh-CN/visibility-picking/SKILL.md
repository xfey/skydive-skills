---
name: unity-visibility-picking
title: "场景可见性、隔离与拾取锁定"
description: "隐藏层级分支、防止误选可见几何体，并穿透重叠网格选择对象。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Hierarchy", "Scene Visibility", "Scene Picking", "Isolation"]
sources:
  - title: "Unity 6 · 场景可见性"
    url: "https://docs.unity3d.com/cn/current/Manual/SceneVisibility.html"
  - title: "Unity 6 · 场景拾取控件"
    url: "https://docs.unity3d.com/cn/current/Manual/ScenePickingControls.html"
---

# 场景可见性、隔离与拾取锁定

**Hierarchy → Scene Visibility / Scene Picking**

隐藏层级分支、防止误选可见几何体，并穿透重叠网格选择对象。

- 悬停在层级窗口左侧。单击眼睛隐藏 Scene 中的分支，Game 视图中仍保持原激活状态。

- 单击拾取图标或在 Scene 按 **L**，禁止在视口中拾取该对象及其后代。仍可从层级窗口选择。

- 按住 **Option**（Alt）单击任一图标只改父级。沿图标列拖动可连续切换多行。

![Eye 隐藏分支 · L 禁止拾取 · Shift + H 隔离选择](./assets/controls.svg)

- 按 **Shift+H** 隔离选中项及子级。再次按键或单击 **Exit** 恢复原可见性，隔离期间的显示改动会丢弃。

- 在 **View Options** 暂停 Scene Visibility，临时显示隐藏对象，保留各行眼睛状态。

- 按住 **⌘**（Ctrl）右键单击重叠对象，从穿透选择菜单中点选。加按 **Shift** 追加到选择集。
