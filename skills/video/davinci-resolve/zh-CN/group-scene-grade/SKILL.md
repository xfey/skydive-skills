---
name: davinci-resolve-group-scene-grade
title: "片段前群组、片段、片段后群组与时间线调色顺序"
description: "用四级节点图区分组内输入校正、单片段微调、群组风格和整条时间线处理。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [片段前群组, 片段后群组, 场景调色, 静帧]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Grouping Clips"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 片段前群组、片段、片段后群组与时间线调色顺序

调色页依次处理四级节点图。每个片段同时只能属于一个群组，群组修改对全部成员生效。

1. 按 **Shift+6** 到 `调色` 页，按住 **Cmd**（Windows **Ctrl**）多选缩略图，右键选 `添加到新群组`。按共同输入或共用处理方式分组。
2. 在节点编辑器上方切到 `片段前群组`。用 `色温` 与 `色调` 校正共同偏色，结果送入各成员的片段节点图。
3. 切到 `片段`，逐镜头调 `偏移`。跟踪窗口也放在这一级，保留各片段独立的运动数据。

![相机校正、单镜调整、场景风格的处理顺序](./assets/stages.svg)

4. 用 `片段后群组` 在单独校正之后统一调整对比度和饱和度。`时间线` 处理所有群组及未分组片段。
5. 复用片段后群组的处理时，右键点击检视器 → `抓取静帧`。打开另一组空白的片段后群组节点图，中键点击画廊中的静帧。复制后两组独立可调。

![用画廊静帧在两个群组间复制片段后风格](./assets/copy.svg)
