---
name: davinci-resolve-take-selector
title: "镜次选择器的滑移、波纹与完成镜次"
description: "在同一切点存放备选镜次，滑移对齐源区间，决定切换时是否波纹移动后续剪辑。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["镜次选择器", "波纹", "滑移", "备选镜次"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 905–906"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=905"
---

# 镜次选择器的滑移、波纹与完成镜次

镜次选择器在一个时间线位置容纳多个来源。调色与合成设置作用于当前启用的镜次。

1. 按 **Shift+4** 到剪辑页，右键点击时间线片段 → `镜次选择器`。从媒体池拖入备选项。标题与生成器无法用作镜次选择器的起始片段。

2. 点击镜次将其激活。在镜次内部水平拖动可滑移源范围，时间线切点不动。

3. 关闭 `波纹` 保持原剪辑区间长度。选择不同时长的镜次前开启波纹，后续切点会按时长差移动。

![滑移改变源帧，波纹改变时长，完成镜次移除备选项](./assets/diagram.svg)

4. 按 **Esc** 收起并保留备选项。双击镜次图标重新打开，星号标出当前镜次。

5. 只保留所选镜次时，收起选择器并右键 → `完成镜次`。其余镜次从该剪辑移除，媒体池中的源素材仍保留。
