---
name: unreal-engine-dynamic-materials
title: "用蓝图驱动动态材质实例"
description: "运行时改变一个网格体插槽的参数，让其他实例保留默认值。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Dynamic Material Instance", "MID", "Set Vector Parameter Value"]
sources:
  - title: "Epic Games · 虚幻引擎中的实例化材质"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/instanced-materials-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中创建和使用材质实例"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-and-using-material-instances-in-unreal-engine?application_version=5.6"
---

# 用蓝图驱动动态材质实例

**Actor蓝图 → 事件图表 → 从网格体组件拖出 → 创建动态材质实例**

运行时改变一个网格体插槽的参数，让其他实例保留默认值。

- 在源材质中开放命名标量、矢量或纹理参数并应用图表。静态开关需要已编译的着色器排列。

- 在BeginPlay调用**组件版** Create Dynamic Material Instance。**元素索引**指定从0开始的材质插槽。无效插槽不会返回实例。

- 源材质留空即使用该插槽当前材质，也可直接指定父级。组件节点会把结果赋回插槽。

![参数 / 默认值 · MID / 插槽绑定 · 更新 / 局部颜色](./assets/controls.svg)

- 右键返回值 → **提升为变量**。后续事件复用此MID引用，始终编辑同一实例。

- 从引用拖出 → **设置矢量参数值**或**设置标量参数值**。准确填写参数名称。多个插槽共享同一MID时会同步变化。
