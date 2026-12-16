---
name: unreal-engine-exposure
title: "手动EV100与自动曝光测光"
description: "锁定亮度或限制场景亮度驱动的自动适应范围。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Auto Exposure", "EV100", "Metering Mode"]
sources:
  - title: "Epic Games · 虚幻引擎中的自动曝光"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/auto-exposure-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的后期处理效果"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.6"
---

# 手动EV100与自动曝光测光

**后期处理体积 → 细节 → 曝光 → 测光模式**

锁定亮度或限制场景亮度驱动的自动适应范围。

- 勾选覆盖，选**自动曝光直方图**按百分位测光，或选**基本自动曝光**按对数亮度平均值测光。

- 扩展范围项目设**最小EV100 / 最大EV100**，否则设最小与最大亮度。上下限相同会关闭适应。加速与减速控制过渡速率。

- **手动**下启用应用物理摄像机曝光，使用光圈N、快门时间t（秒）与ISO。EV100 = log₂(N² × 100 ÷ (t × ISO))。

![直方图 / 测光 · 上下限 / 限制EV · 手动 / 摄像机](./assets/controls.svg)

- 关闭物理曝光时手动EV100按0计算。**曝光补偿**增加一档会让线性曝光翻倍。

- 开启视口**游戏设置**以使用场景曝光。通过**显示 → 可视化 → HDR（眼睛适应）**比较目标与实际EV100。
