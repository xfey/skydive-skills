---
name: obs-studio-source-references
title: "源引用与独立副本"
description: "跨场景复制输入时，分清场景项变换和源设置的作用范围。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["粘贴 (引用)", "粘贴 (副本)", "滤镜"]
sources:
  - title: "Sources Guide"
    url: "https://obsproject.com/zh-cn/kb/sources-guide"
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/zh-cn/kb/keyboard-shortcuts"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 源引用与独立副本

`源`中的每一行代表一次放置。同一输入可以对应多个场景项，各自尺寸可以不同。

1. 选择原行按 **⌘C**（Windows/Linux 用 **Ctrl+C**）。在目标场景的列表中右击选`粘贴 (引用)`。

2. 引用共享`设置`和`滤镜`。修改网址、设备或源滤镜会影响全部引用，适合复用已打开的摄像机。

3. 可以单独缩放、裁剪、排序或切换新行的眼睛图标。隐藏一个引用时，其他引用仍可能显示并保持输入活动。

![两个引用共享同一滤镜链，副本则各有设置](./assets/diagram.svg)

4. 选`粘贴 (副本)`可复制初始设置，之后独立调整。能否复制取决于源类型，两个源仍可能指向同一个媒体文件。

5. 只迁移效果链时，在原源上选`复制滤镜`，在另一个源上选`粘贴滤镜`。以后两边参数可独立修改。
