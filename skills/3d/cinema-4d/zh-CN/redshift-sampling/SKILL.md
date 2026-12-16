---
name: cinema-4d-redshift-sampling
title: "渐进交互预览、区块阈值与降噪"
description: "在同一渲染视图区域分别调整渐进预览与最终统一采样。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["OIDN", "OptiX", "Redshift", "渐进", "区块", "降噪"]
sources:
  - title: "Redshift · Sampling - Advanced"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Sampling+-+Advanced.html"
  - title: "Redshift · Render View"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Render+View.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 渐进交互预览、区块阈值与降噪

在同一渲染视图区域分别调整渐进预览与最终统一采样。

- 在**渲染设置 → Redshift → 高级 → 采样**分别指定交互与最终渲染模式。渐进逐遍更新全图，区块则按区域完成统一采样。

- 开启**自动采样**，区域渲染噪点位置。相同分辨率下可先试阈值 0.01，再试 0.005。阈值越低，允许的估计误差越小，通常发射更多射线。

![渐进 (遍数) · 区块 (阈值) · 降噪 (OIDN · OptiX)](./assets/controls.svg)

- 关闭自动采样后，最小采样数设置下限，最大值限制自适应细化。显示采样可查看集中区域。像素达到上限时提高最大值才有帮助。

- **降噪**中 OIDN 可跨硬件使用，OptiX 需要兼容的 NVIDIA 显卡。对照未降噪结果查看细节与连续帧稳定性。数值类辅助通道保留原始数据。
