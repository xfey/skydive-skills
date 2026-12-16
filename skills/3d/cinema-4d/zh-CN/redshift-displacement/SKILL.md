---
name: cinema-4d-redshift-displacement
title: "Redshift 置换范围与细分"
description: "将高度图转换成有正负方向的几何偏移，并分配足够的渲染细分。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Redshift", "纹理", "置换", "RS 对象"]
sources:
  - title: "Redshift · Displacement"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Displacement.html"
  - title: "Redshift · Tessellation And Displacement"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Tessellation+And+Displacement.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# Redshift 置换范围与细分

将高度图转换成有正负方向的几何偏移，并分配足够的渲染细分。

- 在 Redshift 节点编辑器按 Raw 加载标量纹理，接到 **Displacement → TexMap**。置换接 **Output → Displacement**，材质另接 Surface。

- 中灰为零位时用 **Change Range** 把 0…1 映射为 −1…1。缩放 2 时端值为 −2 与 +2，之后再乘对象系数。黑色不动则保留 0…1。

![纹理 (Raw · 0 … 1) → 置换 (−1 … +1) → RS 对象 (细分)](./assets/controls.svg)

- 在 **Redshift 对象**标签覆写该网格的细分和置换。顶点置换需增加细分，使网格可以表现最小的必要特征。

- 手动设置置换上限需覆盖缩放后的最大绝对偏移，否则会裁掉几何。矢量贴图应匹配编码空间与切线 UV 集，不可把 RGB 当成单一高度。
