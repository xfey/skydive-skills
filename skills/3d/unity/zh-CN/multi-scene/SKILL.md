---
name: unity-multi-scene
title: "叠加加载、活动场景与联合烘焙"
description: "指定新根对象的归属，单独保存场景，区分卸载与移除。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Multi-Scene Editing", "Set Active Scene", "Lighting"]
sources:
  - title: "Unity 6 · 设置多个场景"
    url: "https://docs.unity3d.com/cn/current/Manual/setupmultiplescenes.html"
  - title: "Unity 6 · 烘焙多个场景的数据"
    url: "https://docs.unity3d.com/cn/current/Manual/bakemultiplescenes.html"
---

# 叠加加载、活动场景与联合烘焙

**Project → Scene asset → Open Scene Additive**

指定新根对象的归属，单独保存场景，区分卸载与移除。

- 右键场景资源选择叠加打开，或将多个场景拖入层级窗口。各自有独立标题和未保存标记。

- 从场景标题菜单选 **Set Active Scene**。粗体项提供环境设置，也是新建根对象的默认归属。

- 将根对象拖到另一个场景标题可转移归属。展开两棵树，区分移入场景与挂到其他对象下。

![Additive 叠加加载 · Active 接收新根对象 · Bake 联合烘焙](./assets/controls.svg)

- 在标题菜单用 **Save Scene** 单独保存，或用 **Save All** 全部保存。转移对象会同时改动源和目标场景。

- **Unload Scene** 卸载内容并保留可重载的标题。**Remove Scene** 移除该行，Project 中的资源仍在。

- 需要跨场景投影时一起加载相关场景，在 **Window → Rendering → Lighting** 单击 **Generate Lighting**，保存所有受影响场景。
