---
name: davinci-resolve-group-scene-grade
title: "用片段前群组和片段后群组统一场景调色"
description: "用三个处理阶段分别管理相机校正、单镜头微调和场景风格。"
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

# 用片段前群组和片段后群组统一场景调色

同一房间的双机位素材，可在场景内按机位分组。每个片段同时只能属于一个群组。

1. 在 `调色` 页按住 **Cmd**（Windows **Ctrl**）多选 A 机缩略图。右键选 `添加到新群组`，命名为 **室内 A**。B 机同理建 **室内 B**。
2. 在节点编辑器上方切到 `片段前群组`。用 `色温`、`色调` 修正整组镜头的固定偏色。切换两个 A 机镜头看共同变化，B 机单独校正。
3. 切回 `片段`。以同一面灰墙为参照，逐镜头用 `偏移` 调整曝光。跟踪窗口也放在此级别，让各镜头保留独立运动数据。

![相机校正、单镜调整、场景风格的处理顺序](./assets/stages.svg)

4. 在 A 机切到 `片段后群组`。设定全场对比度和饱和度，右键点击检视器 `抓取静帧`，标记为 **室内 POST**。
5. 选 B 机，打开空白的 `片段后群组` 节点图，鼠标中键点击该静帧。此操作复制一次风格，此后 A 机的修改只影响 A 组。`时间线` 级别的调整会影响所有场景。

![用画廊静帧在两个群组间复制片段后风格](./assets/copy.svg)
