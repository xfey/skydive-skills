---
name: unreal-engine-umg-anchors
title: "画布锚点、对齐与Z顺序"
description: "相对父控件定位子控件，控制插槽拉伸方式。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Widget Blueprint", "Canvas Panel", "Anchors", "Alignment"]
sources:
  - title: "Epic Games · 虚幻引擎UI中的UMG锚点"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/umg-anchors-in-unreal-engine-ui?application_version=5.6"
  - title: "Epic Games · UMG UI设计器快速入门"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/umg-ui-designer-quick-start-guide-in-unreal-engine?application_version=5.5"
---

# 画布锚点、对齐与Z顺序

**控件蓝图 → 设计器 → 层级 → 画布面板子项 → 细节 → 插槽**

相对父控件定位子控件，控制插槽拉伸方式。

- 打开**锚点**预设。最小与最大值按父容器比例定义，(0,0)为左上，(1,1)为右下。

- 同轴两锚点重合时，偏移表示位置与尺寸。**对齐**决定从位置减去多少比例的控件尺寸。

- 居中时将两个锚点及对齐设为(0.5,0.5)，位置归零。只改渲染变换枢轴点仅改变变换中心。

![锚点 / 参照 · 拉伸 / 边距 · Z顺序 / 层叠](./assets/controls.svg)

- 沿某轴分开锚点即可拉伸。该轴偏移变为两端边距。全拉伸且边距为零时填满父级。

- 同一画布内 **Z顺序** 较高的项绘制在上层。用**屏幕尺寸**切换宽高比，观察边缘距离。
