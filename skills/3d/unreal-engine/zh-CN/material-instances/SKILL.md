---
name: unreal-engine-material-instances
title: "材质实例覆盖与着色器排列"
description: "在母材质中开放控件，让多级实例继承默认值。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Material Instance", "Scalar Parameter", "Static Switch"]
sources:
  - title: "Epic Games · 在虚幻引擎中创建和使用材质实例"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-and-using-material-instances-in-unreal-engine?application_version=5.6"
---

# 材质实例覆盖与着色器排列

**材质图表 → 右键单击表达式 → 转换为参数**

在母材质中开放控件，让多级实例继承默认值。

- 按住 **S** 单击放置标量参数，按住 **V** 单击放置矢量参数。指定唯一名称、组与排序优先级。

- 将纹理采样转为纹理参数，替换时保持采样器类型兼容。应用并保存父材质。

- 右键点击资产 → **创建材质实例**。打开后勾选参数即可覆盖继承值，取消勾选恢复跟随**父级**。

![标量 / 实时数值 · 矢量 / 实时颜色 · 静态开关 / 编译](./assets/controls.svg)

- 从子实例再创建实例。标量、矢量及兼容纹理修改无需重新编译着色器，会传递给未局部覆盖的后代。

- **静态开关参数**在编译时选择分支。更改可能触发新排列编译，n个独立开关最多产生2ⁿ种组合。
