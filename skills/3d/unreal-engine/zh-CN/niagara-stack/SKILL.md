---
name: unreal-engine-niagara-stack
title: "Niagara发射器堆栈与粒子生命周期"
description: "按运行时机和属性归属选择模块所在的执行组。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "Niagara System", "Emitter Update", "Particle Spawn", "Renderer"]
sources:
  - title: "Epic Games · 虚幻引擎Niagara概述"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/overview-of-niagara-effects-for-unreal-engine?application_version=5.5"
  - title: "Epic Games · 在虚幻引擎中创建视觉效果"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-visual-effects-in-niagara-for-unreal-engine?application_version=5.5"
---

# Niagara发射器堆栈与粒子生命周期

**内容浏览器 → 添加 → 特效处理（FX）→ Niagara系统 → 打开 → 系统概览**

按运行时机和属性归属选择模块所在的执行组。

- 从模板添加发射器并选择其堆栈。系统组影响整个效果，发射器组在各实例初始化或更新时运行。

- 在**发射器更新**添加 Spawn Rate 设置每秒生成数，或用 Spawn Burst Instantaneous 在指定发射器时间生成一批。

- 在**粒子生成 → Initialize Particle**设置生命周期、颜色与精灵尺寸。添加形状位置和速度模块设置初值。

![发射器 / 速率 · 生成 / 初始化 · 更新 / 年龄0–1](./assets/controls.svg)

- 在**粒子更新**中把力模块放在 Solve Forces and Velocity 上方。用归一化年龄驱动颜色缩放，出生为0，死亡为1。

- 在**渲染**中选择精灵、网格体或条带渲染器。匹配材质用途和属性绑定。稳定时存活数约为生成率乘平均寿命。
