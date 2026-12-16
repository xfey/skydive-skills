---
name: unreal-engine-blend-spaces
title: "混合空间采样与输入平滑"
description: "根据一个或两个连续输入在兼容动画间插值。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Blend Space", "Axis Settings", "Smoothing Time"]
sources:
  - title: "Epic Games · 虚幻引擎中的混合空间"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/blend-spaces-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的动画蓝图"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animation-blueprints-in-unreal-engine?application_version=5.6"
---

# 混合空间采样与输入平滑

**内容浏览器 → 添加 → 动画 → 混合空间或一维混合空间**

根据一个或两个连续输入在兼容动画间插值。

- 选择骨架。在**资产细节 → 轴设置**中命名各轴，按驱动变量的单位设置上下限。

- 速度可用单轴，另加方向轴可设−180°至180°。启用**环绕输入**时两端动画要兼容，以免跳变。

- 从资产浏览器拖动序列到采样坐标。按住 **Shift** 对齐。避免采样不均产生狭长三角形。

![坐标轴 / 范围 · 采样 / 权重 · 平滑 / 响应](./assets/controls.svg)

- 按住 **⌘（Ctrl）** 移动预览，再按 **⌥（Alt）** 检查采样影响。平滑时间过滤输入移动，权重速度限制各采样权重的变化。

- 将资产拖入动画图表，把变量接到轴引脚并连接姿势输出。未启用环绕时，超出轴范围的输入会被钳制。
