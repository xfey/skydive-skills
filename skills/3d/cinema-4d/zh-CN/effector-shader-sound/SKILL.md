---
name: cinema-4d-effector-shader-sound
title: "着色器采样与声音探针"
description: "将亮度或音频频段映射到克隆变换与颜色。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["运动图形", "效果器", "着色器", "声音", "分布"]
sources:
  - title: "Cinema 4D 2026 · Shader · Shading"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OESHADER-ID_MG_SHADER_GROUPSHADER.html"
  - title: "Cinema 4D 2026 · Sound · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OESOUND-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Plain · Parameter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPLAIN-ID_MG_BASEEFFECTOR_GROUPPARAMETER.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 着色器采样与声音探针

将亮度或音频频段映射到克隆变换与颜色。

- 选克隆后执行**运动图形 → 效果器 → 着色器**。在着色页加载灰度渐变，在参数中设置正 Y 偏移，将亮度转为高度。

- 基于纹理采样时链接目标材质标签并调整投射。用**颜色模式 → 效果器颜色**将采样的 RGB 传给克隆。

![着色器 (黑 → 白) · 声音 (低频 → 高频) · 分布 (探针 → 克隆)](./assets/controls.svg)

- 在**声音 → 效果器**加载音轨。添加探针可在振幅与频率图上创建范围。收窄频率上下限以隔离频段。

- 多个探针可用**迭代**在克隆间轮换，用**分布**分组铺开。先调探针范围，再提高整体强度。
