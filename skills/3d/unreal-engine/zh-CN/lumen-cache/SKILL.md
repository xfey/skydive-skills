---
name: unreal-engine-lumen-cache
title: "诊断Lumen场景与表面缓存缺口"
description: "区分几何体缺失、卡片覆盖不足和间接光噪点。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Lumen Scene", "Surface Cache", "Final Gather Quality"]
sources:
  - title: "Epic Games · 虚幻引擎中的Lumen技术细节"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的Lumen全局光照和反射"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.6"
---

# 诊断Lumen场景与表面缓存缺口

**视口 → 有光照 → Lumen → 概览**

区分几何体缺失、卡片覆盖不足和间接光噪点。

- 将 **Lumen场景**与有光照视图比较。小物体缺失可调高后期处理体积的 **Lumen场景细节**，视图距离控制覆盖范围。

- 选择**表面缓存**。粉色表示覆盖缺失，在反射中可能变黑。用 `r.Lumen.Visualize.CardPlacement 1` 显示捕获卡片，0隐藏。

- 静态网格体编辑器 → **LOD 0 → 构建设置 → 最大Lumen网格体卡片数**可增加预算。深凹区域仍无法覆盖时拆分几何体。

![场景 / 几何体 · 缓存 / 覆盖 · 采集 / 质量](./assets/controls.svg)

- 在体积中提高**最终采集质量**减少漫反射间接光噪点。**Lumen场景光照质量**改善反射中可见的场景光照。

- 软件追踪漏光时查看**显示 → 可视化 → 网格体距离场**。薄面可加厚，或提高距离场分辨率缩放。
