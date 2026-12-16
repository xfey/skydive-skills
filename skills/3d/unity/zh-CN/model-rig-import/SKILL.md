---
name: unity-model-rig-import
title: "FBX 比例、骨架类型与 Avatar 来源"
description: "先处理源单位和根节点，再决定模型间如何共用动画。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Model Importer", "Rig", "Generic", "Humanoid"]
sources:
  - title: "Unity 6 · 骨架 (Rig) 选项卡"
    url: "https://docs.unity3d.com/cn/current/Manual/FBXImporter-Rig.html"
  - title: "Unity 6 · 模型 (Model) 选项卡"
    url: "https://docs.unity3d.com/cn/current/Manual/FBXImporter-Model.html"
---

# FBX 比例、骨架类型与 Avatar 来源

**Project → FBX → Inspector → Model**

先处理源单位和根节点，再决定模型间如何共用动画。

- 用已知尺寸对照 Unity 单位。**Convert Units** 处理文件单位，**Scale Factor** 额外乘以倍率。

- 在 **Rig → Animation Type** 中，无动画网格选 **None**，旧版 Animation 组件用 **Legacy**。

- **Generic** 保留任意层级。选 **Create From This Model**，指定 **Root node** 以区分整体位移和骨骼运动。

![Model 单位换算 · Generic 根节点 · Humanoid 骨骼映射](./assets/controls.svg)

- **Humanoid** 将双足骨架映射为人体肌肉。应用后进入 **Configure** 检查必需骨骼，再做重定向。

- 同一骨架导出的纯动画文件可选 **Avatar Definition → Copy From Other Avatar** 并指定 **Source**。

- **Optimize Game Objects** 会精简层级中的骨骼变换。将挂点加入 **Extra Transforms to Expose** 后应用。
