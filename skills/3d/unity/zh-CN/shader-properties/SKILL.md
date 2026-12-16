---
name: unity-shader-properties
title: "Shader Graph 黑板属性与子图"
description: "公开材质输入，将重复节点链转换成带类型端口的可复用子图。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "Shader Graph", "Blackboard", "Sub Graph", "Exposed"]
sources:
  - title: "Shader Graph 17 · Blackboard"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/Blackboard.html"
  - title: "Shader Graph 17 · Create a Sub Graph"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/Create-Sub-Graph.html"
---

# Shader Graph 黑板属性与子图

**Assets → Create → Shader Graph → URP → Lit Shader Graph**

公开材质输入，将重复节点链转换成带类型端口的可复用子图。

- 双击资源，在图工具栏显示 **Blackboard** 黑板与 **Graph Inspector**。

- 用 **Blackboard → +** 新建 Color 或 Float，选中后设置默认值、显示名和内部 **Reference**。

- 开启 **Exposed** 让每个材质独立调节。将属性拖到画布生成节点，重复拖同一属性可共用数值。

![Blackboard 颜色输入 · Multiply 颜色相乘 · Sub Graph 可复用端口](./assets/controls.svg)

- 按 **空格** 添加 **Multiply**，接入采样 RGB 与着色颜色，将结果连到 **Fragment → Base Color**。

- 选中运算节点，右键 **Convert To Sub-graph** 并保存。跨越选区的连线会变成替代节点的端口。

- 打开子图，在黑板命名输入，在 **Output** 定义输出。保存后将资源拖入其他兼容图。
