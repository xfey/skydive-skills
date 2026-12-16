---
name: cinema-4d-mospline-text
title: "运动样条生长与文本效果器层级"
description: "可控制样条的生长区间，也可对字母、单词、行和整段文本分别施加变换。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["MoText", "运动样条", "扫描", "文本"]
sources:
  - title: "Cinema 4D 2026 · MoSpline · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOSPLINE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Text · Letters"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_TEXT-MGTEXTOBJECT_GROUPCHAR.html"
  - title: "Cinema 4D 2026 · Sweep object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSWEEP-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 运动样条生长与文本效果器层级

可控制样条的生长区间，也可对字母、单词、行和整段文本分别施加变换。

- 在**运动图形 → 运动样条 → 对象**，简单模式生成线条，样条模式处理链接的源，海龟模式解释生长规则。简单模式提高步幅细分可表现急弯。

- 将**终点**从 0% 动画到 100%。生长模式决定整条样条共用一个区间还是各段分别生长。把运动样条放入扫描，排在截面后。

![运动样条 (开始 → 终点) · 扫描 (截面与路径) · 文本 (分层轴心)](./assets/controls.svg)

- 用 **⇧C → 文本**创建原称 MoText 的运动图形文本。文本样条只提供轮廓，需另配生成器。文本对象直接用深度控制挤出。

- 把效果器拖入**字母**层可逐字旋转，放入**单词**层则成组运动。各层都有独立轴心，移向基线可让文字绕底边翻转。
