---
name: davinci-resolve-alpha-graphics-master
title: "QuickTime 导出 Alpha 与直接、预乘模式"
description: "单个片段导出时保留半透明边缘，排查直接与预乘 Alpha 解读不一致造成的黑白边。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [透明通道, DNxHR 444, ProRes 4444, 预乘, 交付]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 18 视觉特效指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 187 · Export Alpha Channels, p. 4023"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# QuickTime 导出 Alpha 与直接、预乘模式

**导出 Alpha** 保留合成结果的透明信息。白色不透明，黑色透明，灰阶表示半透明。下方若铺满不透明纯色，整幅画面的 Alpha 就会变白。

1. 按 **Shift+4** 在 `剪辑` 页关闭底片轨道和纯色生成器。若 Fusion 有铺满画面的底层 `Background`（背景），设 `Alpha` 为 **0**。查看最终 Alpha，柔化边缘应有灰色软边。
2. 用 **I**、**O** 标出完整动画，按 **Shift+8** 到 `交付 > 自定义导出 > 单个片段`，选入点至出点范围，纯图形关闭音频导出。

![白色主体、灰色阴影与透明背景](./assets/alpha.svg)

3. `格式` 选 `QuickTime`，编码类型选 **DNxHR 444** 或可用的 **Apple ProRes 4444**。在帧率下方勾选 `导出 Alpha`。若没有复选框，检查编码器及类型能否保存透明通道。
4. 若可选 `Alpha 模式`，按接收软件的约定设置。50% 透明度的白色，直接（Straight）存 **RGB 1.0**，预乘（Premultiplied）存 **0.5**。预乘值再乘一次 Alpha 会变暗到 **0.25**。
5. 渲染后回导，分别叠在深浅底上。若有黑边或亮边，右键点击导入文件 → `片段属性 > 视频 > Alpha 模式`，改成与导出一致的模式。

![同一半透明边缘的两种存储方式](./assets/math.svg)
