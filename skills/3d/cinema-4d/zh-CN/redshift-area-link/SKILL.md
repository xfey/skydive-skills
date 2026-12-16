---
name: cinema-4d-redshift-area-link
title: "区域光扩散、图案投影与灯光链接"
description: "区分发光面大小、出光方向、照明对象和投影对象。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Redshift", "区域形状", "扩散", "项目"]
sources:
  - title: "Redshift · Redshift C4D Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_C4D_Light.html"
  - title: "Redshift · Light And Shadow Linking"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Light+And+Shadow+Linking.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 区域光扩散、图案投影与灯光链接

区分发光面大小、出光方向、照明对象和投影对象。

- 启用 Redshift 后用 **⇧C → 区域光**。在**对象 → 形状**选矩形或圆盘。增大相对尺寸会柔化阴影。强度固定时曝光 +1 EV 使灯光贡献翻倍。

- 把**扩散**从 1 降向 0，光束逐渐集中到法线方向。大发光面也可收窄溢光，最低值仍有少量发散。

![区域形状 (矩形与圆盘) · 扩散 (1 → 0) · 项目 (包括与排除)](./assets/controls.svg)

- 图案灯可选聚光灯，在灯光颜色纹理中加载黑白图像。调整锥角范围，用**柔化影响图案灯**让图案随阴影一起柔化。

- 在**项目**页拖入对象。包括模式只照亮列表对象，排除模式跳过列表对象。独立切换阴影链接，可保留照明并改变投影关系。
