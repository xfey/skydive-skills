---
name: davinci-resolve-dynamic-exposure-trim
title: "调色页动态与静态关键帧的曝光补偿"
description: "只给一个校正器打关键帧，参照波形图稳定光线变化过程中的曝光。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [动态关键帧, 曝光补偿, 波形图, 调色]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 148 · Keyframing in the Color Page"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 调色页动态与静态关键帧的曝光补偿

**动态关键帧** 在两帧之间插值，**静态关键帧** 在指定帧直接切换参数。将补偿放到独立校正器，保持基础调色不变。

1. 按 **Shift+6** 到 `调色` 页，用 **Option+S**（Windows **Alt+S**）加串行节点。在 `示波器 > 波形图` 找一个持续可见的中间调作为参考，例如 SDR 刻度 **60 IRE**。
2. 展开 `关键帧`，在该节点的 `校正器` 轨道上，把播放头移到变暗前最后一个稳定帧，右键点击轨道，选 `添加动态关键帧`，保持默认值。到亮度稳定后的首个暗帧再加一个。

![两个关键帧之间逐渐增加补偿](./assets/ramp.svg)

3. 在第二个菱形处提高 `中灰` 主控轮，直到参考区域回到 **60 IRE** 附近。用 **[** 和 **]** 在关键帧之间跳转，对比同一位置。
4. 右键点击菱形 → `更改动态属性`。起点控制该帧之后的变化速度，终点控制到达该帧之前的变化速度。需要跳变时，右键点击校正器轨道，选 `添加静态关键帧`。

![云影补偿前后的参考区域波形](./assets/levels.svg)
