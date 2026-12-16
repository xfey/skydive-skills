---
name: cinema-4d-redshift-fog-volume
title: "环境雾、灯光散射与 VDB 通道"
description: "用全局距离衰减表现雾霭，或用标准体积为有限密度网格着色。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Redshift", "环境雾", "体积散射", "标准体积"]
sources:
  - title: "Redshift · Volumetric Scattering And Fog"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Volumetric+Scattering+And+Fog.html"
  - title: "Redshift · Volume Object"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Volume+Object.html"
  - title: "Redshift · Material Standard Volume"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Material+Standard+Volume.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 环境雾、灯光散射与 VDB 通道

用全局距离衰减表现雾霭，或用标准体积为有限密度网格着色。

- 用 **⇧C → Redshift 环境**开启体积散射。减小**视距(m)** 会加强衰减。达到该距离时约 90% 的光已被吸收。

- 将灯光体积贡献提高到零以上以显示光束。在 0 附近调整各向异性，改变前向和后向散射比例。用高度与地面点限定低雾。

![环境雾 (视距) · 体积散射 (各向异性) · 标准体积 (density)](./assets/controls.svg)

- 局部体积用 **Redshift Volume** 加载 .vdb 文件或序列。读取网格名称并保留大小写。按缓存起始帧调整序列时间。

- 将 **Standard Volume** 接到材质输出的 Volume 端口。在 Channel 填入密度网格名。热发光可使用温度网格，发光强度与散射分开调节。
