---
name: cinema-4d-volume-filters
title: "SDF 平滑、扩张与表面提取"
description: "转成多边形前先过滤距离值，控制圆角与壁厚。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["体素生成", "SDF", "体素尺寸", "SDF 平滑", "SDF 扩张和腐蚀"]
sources:
  - title: "Cinema 4D 2026 · Volume Builder · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMEBUILDER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Volume Filter · Filter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMEFILTER-ID_VOLUMEFILTER_FILTERTAB.html"
  - title: "Cinema 4D 2026 · Volume Mesher · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMETOMESH-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# SDF 平滑、扩张与表面提取

转成多边形前先过滤距离值，控制圆角与壁厚。

- 在**体素生成 → 对象**中，把 **SDF 平滑**放到已合并输入上方。若只需圆滑一个输入，将滤镜与该输入放在同一文件夹。

- 逐次提高**迭代**。反复平均可磨圆凸棱，也可能抹掉窄槽。体素减小后，相同体素半径覆盖的实际距离更短。

![体素尺寸 (分辨率) → SDF 平滑 (迭代) → SDF 扩张和腐蚀 (偏移)](./assets/controls.svg)

- **SDF 扩张和腐蚀**按偏移移动边界。改变正负号可切换膨胀与收缩。内外体素范围要足以容纳位移。

- 在**体积网格**用表面阈值选择提取的等值面。提高自适应可减少平坦区域面数，轮廓出现折线时降低该值。
