---
name: unreal-engine-niagara-gpu
title: "Niagara用户参数、GPU模拟与固定边界"
description: "开放实例参数，避免GPU粒子仍可见时系统被剔除。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "Niagara", "User Parameters", "GPUCompute Sim", "Fixed Bounds"]
sources:
  - title: "Epic Games · 虚幻引擎Niagara概述"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/overview-of-niagara-effects-for-unreal-engine?application_version=5.5"
  - title: "Epic Games · Niagara的伸缩性和最佳实践"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/scalability-and-best-practices-for-niagara?application_version=5.6"
---

# Niagara用户参数、GPU模拟与固定边界

**Niagara系统编辑器 → 用户参数 → +**

开放实例参数，避免GPU粒子仍可见时系统被剔除。

- 添加指定类型的User参数，例如浮点型。在模块输入下拉菜单中选择**链接输入**，指定对应User值。

- 选择关卡内Niagara组件 → **用户参数**，为单个实例覆盖默认值。重置覆盖即可恢复继承。

- 打开**发射器属性 → 模拟目标 → GPUCompute Sim**。处理不支持的模块警告。系统与发射器管理仍消耗CPU时间。

![用户 / 实例 · GPU / 模拟 · 边界 / 剔除](./assets/controls.svg)

- 在能体现粒子运动范围的时刻，用边界工具栏计算固定边界，或手动设置**固定边界**最小与最大值。包括最远运动距离和粒子尺寸。

- 在预览中显示边界，环绕越过原点。边界过紧可能隐藏存活粒子，过大则远处系统也保持活动。
