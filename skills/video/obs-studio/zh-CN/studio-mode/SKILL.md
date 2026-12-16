---
name: obs-studio-studio-mode
title: "工作室模式与场景复制"
description: "在预览中调整布局，转场送到输出，区分场景副本与共享源的修改范围。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["工作室模式", "预览", "输出", "复制场景"]
sources:
  - title: "OBS Studio Overview Guide"
    url: "https://obsproject.com/zh-cn/kb/obs-studio-overview"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 工作室模式与场景复制

`控制按钮 > 工作室模式`把待播画面与直播输出分开。两侧还可以显示同一场景的不同状态。

1. 在`场景`中选择场景送入`预览`。直播和普通录制仍取自`输出`。

2. 在两侧画面之间的齿轮菜单开启`复制场景`，再移动、裁剪或隐藏正在播出的场景项。这些操作只改变场景项。

3. `复制源`依赖`复制场景`，可进一步隔离支持复制的源设置。采集源和媒体源仍可能共享，额外实例也会增加开销。

![B 送入输出，原输出 A 回到预览](./assets/diagram.svg)

4. 点`转场动画`执行当前转场，或在`快捷转场`选预设。支持手动控制的转场可拖动 T 形推杆控制进度。

5. 开启`在转场动画之后切换预览/输出场景`，原输出就回到预览侧，便于切回。
