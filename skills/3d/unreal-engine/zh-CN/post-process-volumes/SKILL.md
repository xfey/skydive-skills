---
name: unreal-engine-post-process-volumes
title: "后期处理体积混合、渲染覆盖与TSR"
description: "在全局默认值上叠加局部后期效果，并定位时间上采样设置。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Post Process Volume", "Infinite Extent", "TSR"]
sources:
  - title: "Epic Games · 虚幻引擎中的后期处理效果"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的时间超级分辨率"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/temporal-super-resolution-in-unreal-engine?application_version=5.6"
---

# 后期处理体积混合、渲染覆盖与TSR

**放置Actor → 体积 → 后期处理体积 → 细节**

在全局默认值上叠加局部后期效果，并定位时间上采样设置。

- 在**后期处理体积设置**启用**无限范围（无边界）**作为全局基准。局部区域保持关闭。

- 勾选各属性旁的覆盖框。满权重时冲突属性由更高**优先级**决定。相同优先级的顺序不确定。

- **混合半径**控制有界体积外的渐变距离，**混合权重**从0到1缩放贡献。摄像机自身的后期处理还会影响结果。

![边界 / 渐变半径 · 优先级 / 顺序 · 权重 / 0–1](./assets/controls.svg)

- 在**全局光照 → 方法**与**反射 → 方法**覆盖为Lumen。先在项目中启用所需渲染功能。

- 在**项目设置 → 渲染 → 默认设置 → 抗锯齿方法**选**时间超级分辨率**。TSR由渲染器设置，体积无法单独覆盖。`r.ScreenPercentage 70` 使上采样前像素数约为原生的49%。
