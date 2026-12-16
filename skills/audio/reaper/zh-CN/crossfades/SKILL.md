---
name: reaper-crossfades
title: "自动交叉淡化与交叉淡化编辑器"
description: "调整重叠段两侧的曲线，试听交接位置与持续时间。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动交叉淡化", "交叉淡化编辑器", "淡变"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 145"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=145"
  - title: "REAPER Videos · The Crossfade Editor"
    url: "https://www.reaper.fm/videos.php#2-cqEofBG70"
---

# 自动交叉淡化与交叉淡化编辑器

1. 按 **⌥X**（**Alt+X**）切换 `Options > Auto-crossfade media items when editing`。在同一分道重叠两个音频对象，即可生成相向淡变。

2. 向内拖对象上角设置单侧淡变。右键点曲线选形状。重叠长度决定两份素材能同时发声多久。

3. 双击交叉淡化顶部附近，或选 `Edit > Crossfade Editor`。点曲线选定相邻的一对对象。

![重叠段增益](./assets/diagram.svg)

4. 分别调整左对象淡出和右对象淡入。联动两侧编辑时，改变长度会围绕同一中心对称展开。

5. 互补线性淡变可让两份同相同幅的相同信号保持原电平。等功率曲线适合相关性低的素材，相关性高时中段可能变响。

6. 用编辑器走带控件循环试听接缝及前后内容。若听到两个起音重叠，可移开交接位置或缩短重叠段。
