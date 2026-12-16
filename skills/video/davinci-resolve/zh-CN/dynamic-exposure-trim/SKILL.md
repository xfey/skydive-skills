---
name: davinci-resolve-dynamic-exposure-trim
title: "用动态关键帧补偿镜头内的曝光变化"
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

# 用动态关键帧补偿镜头内的曝光变化

云层遮住阳光时，用人物旁同一块墙面作参照。补偿单独放一个节点，方便随时修改基础平衡。

1. 在 `调色` 页先校正较亮一端。按 **Option+S**（Windows **Alt+S**）加串行节点，标为 **云影**。在 `示波器 > 波形图` 记下亮处墙面的位置，例如 SDR 刻度 **60 IRE**。
2. 展开 `关键帧`，在该节点的 `校正器` 轨道上，把播放头移到变暗前最后一个稳定帧，右键点击轨道，选 `添加动态关键帧`，保持默认值。到亮度稳定后的首个暗帧再加一个。

![两个关键帧之间逐渐增加补偿](./assets/ramp.svg)

3. 在第二个菱形处提高 `中灰` 主控轮，直到墙面回到 **60 IRE** 附近。用 **[** 和 **]** 在关键帧之间跳转，对比同一位置。
4. 若光线起初下降很慢，右键点击首个菱形 → `更改动态属性`，试把 `叠化起点` 设为 **2**。中途仍短暂变暗时，在低谷补一个动态关键帧修正。

![云影补偿前后的墙面波形](./assets/levels.svg)
