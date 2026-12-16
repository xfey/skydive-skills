---
name: cinema-4d-redshift-aov-output
title: "AOV 管理器、多通道 EXR 与直接输出"
description: "在 Cinema 4D 多层图像流程和 Redshift 独立 AOV 文件设置之间选择。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Redshift", "AOV 管理器", "多通道", "直接输出"]
sources:
  - title: "Redshift · Intro to AOVs"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Intro+to+AOVs.html"
  - title: "Redshift · AOV - Advanced"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/AOV+-+Advanced.html"
  - title: "Cinema 4D 2026 · Render Setting · Save"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DRENDERSETTINGS-RDATA_GROUP_SAVE.html"
  - title: "Redshift · EXR Topics"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/EXR+Topics.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# AOV 管理器、多通道 EXR 与直接输出

在 Cinema 4D 多层图像流程和 Redshift 独立 AOV 文件设置之间选择。

- 按 **⌘B**（Windows **Ctrl+B**），选 **Redshift → AOV → 显示 AOV 管理器**。模式设启用，添加需要的照明与辅助通道。仅批处理模式不输出交互通道。

- 用**多通道**时同时打开 Cinema 4D 全局多通道和对应 AOV 的多通道开关。在**保存 → 多通道图像**设置路径、OpenEXR 与多层文件，可用于图片查看器和合成。

![AOV 管理器 (主图与分层) · 多通道 (图片查看器) · 直接输出 (多部分 EXR)](./assets/controls.svg)

- 原生文件逐项启用**直接输出**，设置文件名前缀、格式、位深和压缩。**多部分 EXR** 把兼容的通道写到同一文件中，各部分仍相互独立。

- 两个开关同时打开会写出两套文件。可在 **Redshift 渲染视图**切换查看各通道。即使其他通道走多通道，依赖元数据的 Cryptomatte 也要直接输出。
