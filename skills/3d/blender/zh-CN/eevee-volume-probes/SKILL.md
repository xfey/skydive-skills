---
name: blender-eevee-volume-probes
title: "EEVEE 体积光照探头的分辨率、偏差与烘焙"
description: "在空间中布置漫射光采样，区分网格漏光与烘焙噪点。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["EEVEE", "体积光照探头", "辐照度", "烘焙"]
sources:
  - title: "Blender 4.5 · 光照探头体积"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/eevee/light_probes/volume.html"
  - title: "Blender 4.5 · 光照探头"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/eevee/light_probes/index.html"
---

# EEVEE 体积光照探头的分辨率、偏差与烘焙

体积探头用三维栅格存储间接漫射光，烘焙范围外回退到世界环境漫射光。

- 选 **EEVEE**，物体模式按 **Shift+A → 光照探头 → 体积**。缩放范围覆盖受光表面，将栅格轴对齐主要边界。

- 在 **物体数据 → 烘焙 → 分辨率** 分别设置 X、Y、Z。**8 × 8 × 4** 有 256 个采样点，三轴都加倍则点数变为八倍。

- 提高 **烘焙采样** 减少单点噪波。空间过渡缺失时提高相应方向的分辨率，或在局部加一个更小的探头。

![同一栅格切片的空间采样](./assets/controls.svg)

- 在 **物体数据 → 烘焙** 点 **烘焙光照缓存**。通过 **视图显示 → 数据** 查看漫射采样球。移动探头或改变静态照明后删除并重建缓存。

- 薄面漏光时小幅提高 **法向偏移**。**视图偏移** 过大会让漫射光随摄像机变化。先纠正位置不当的采样点，再增加偏差。
