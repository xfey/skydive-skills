---
name: davinci-resolve-resolve-color-management
title: "达芬奇色彩管理的输入、时间线与输出转换"
description: "为不同摄影机指定源色彩空间，选择自动或自定义转换并设置交付色彩空间。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["色彩管理", "RCM", "输入色彩空间", "达芬奇宽色域"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 224–245"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=224"
---

# 达芬奇色彩管理的输入、时间线与输出转换

RCM 在调色之前把各类素材统一到工作空间，调色之后再映射到指定输出空间。

1. 按 **Shift+9** → `色彩管理 > 色彩科学 > DaVinci YRGB 色彩管理`。自动色彩管理提供简化的 SDR 和 HDR 选项。

2. 需要明确指定处理参数时，取消 `自动色彩管理`，将 `色彩处理模式` 设为 `自定义`，`时间线色彩空间` 选 **DaVinci WG/Intermediate**。

3. 在媒体池选中相同规格的非 RAW 素材，右键 → `输入色彩空间`。按记录时的色域与传递函数指定。未标记素材须与项目默认值匹配才能沿用该值。

![摄影机 Log 经宽色域工作空间到 Rec.709 输出](./assets/diagram.svg)

4. 制作 SDR 母版时将 `输出色彩空间` 设为 **Rec.709 Gamma 2.4**。此项改变实际输出信号，交付页色彩空间标签向播放器描述信号。

5. 移除重复的摄影机到工作空间、工作到显示空间 CST。LUT 要求其他空间时，在 LUT 前转换进去，之后再转回工作空间。
