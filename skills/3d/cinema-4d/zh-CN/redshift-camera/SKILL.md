---
name: cinema-4d-redshift-camera
title: "Redshift 曝光、对焦、辉光与 LUT"
description: "可把光学模糊与亮度分开控制，也可按物理相机曝光，再叠加镜头和色彩效果。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["曝光", "LUT", "Redshift", "光学", "Bokeh", "后期效果"]
sources:
  - title: "Redshift · Redshift Camera Object"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_Camera_Object.html"
  - title: "Redshift · Bokeh"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Bokeh.html"
  - title: "Redshift · PostFX"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/PostFX.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# Redshift 曝光、对焦、辉光与 LUT

可把光学模糊与亮度分开控制，也可按物理相机曝光，再叠加镜头和色彩效果。

- 在 **Redshift 相机 → 光学 → 曝光类型**选仅 EV 独立调亮度。电影模式让 ISO、光圈和快门时间共同决定曝光，ISO 翻倍提高一档。

- 开启**景深 → Bokeh**。用视窗手柄设置对焦距离，或链接对焦对象。手动控制时关闭自动对焦距离，可在侧视图显示焦平面。

![光学 (仅 EV 与电影) · Bokeh (f2.8 → f8) · 后期效果 (辉光与 LUT)](./assets/controls.svg)

- 构图不变时 f/2.8 比 f/8 景深浅。光圈叶片控制光斑形状。电影模式收小光圈还会降低曝光。

- 在**镜头光晕**开启辉光，用阈值限定高光。在**色彩校正**加载 LUT，匹配其所需的对数或显示输入，调整强度。后期应避免重复套用同一外观。
