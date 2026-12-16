---
name: obs-studio-multiview-projectors
title: "多视图切换与独立投影"
description: "将切换网格、固定场景或当前输出单独送到窗口或整块屏幕。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["多视图", "投影", "多视图布局"]
sources:
  - title: "Power of Projectors"
    url: "https://obsproject.com/zh-cn/kb/power-of-projectors"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
  - title: "OBS Studio 31.0 · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/zh-CN.ini"
---

# 多视图切换与独立投影

多视图跟随场景列表。场景投影始终显示指定合成画面，主输出切换时也保持不变。

1. 打开`视图 > 打开多视图`。选显示器可全屏，选`新窗口`可独立显示。OBS 31 分列为`多视图（全屏）`与`多视图（窗口）`。

2. 在`设置 > 常规 > 多视图`中设定`多视图布局`。右击场景取消`在多视图中显示`即可从网格排除，仍保留原场景。

3. 启用`单击以切换场景`后，单击小窗在`工作室模式`下送往预览，在普通模式下直接切换。只作监看时可关闭鼠标切换。

![预览与输出下方的八个场景小窗及独立投影窗口](./assets/diagram.svg)

4. 右击场景选`打开场景投影`，右击源选`打开源投影`。OBS 31 的场景菜单是`全屏投影（场景）`和`窗口投影（场景）`。要跟随切换，直接在输出画面打开投影。

5. 专用屏幕可在`设置 > 常规 > 投影窗口`中启用`投影窗口中隐藏光标`和`退出时保存投影窗口设置`。
