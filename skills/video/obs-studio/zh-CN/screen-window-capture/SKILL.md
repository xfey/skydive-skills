---
name: obs-studio-screen-window-capture
title: "显示器、应用与窗口采集"
description: "选择采集范围，区分 ScreenCaptureKit、Windows 图形采集和 Linux 后端。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["macOS 屏幕采集", "显示器采集", "窗口采集", "PipeWire"]
sources:
  - title: "Window Capture Sources"
    url: "https://obsproject.com/zh-cn/kb/window-capture-sources"
  - title: "macOS Screen Capture Source"
    url: "https://obsproject.com/zh-cn/kb/macos-screen-capture-source"
  - title: "OBS Studio · mac-capture · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-capture/data/locale/zh-CN.ini"
  - title: "OBS Studio · win-capture · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-capture/data/locale/zh-CN.ini"
  - title: "OBS Studio 31.0 · win-capture · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/plugins/win-capture/data/locale/zh-CN.ini"
---

# 显示器、应用与窗口采集

显示器采集包含遮挡在上面的窗口。窗口采集锁定单个窗口。macOS 应用采集可包含同一应用的多个窗口。

1. macOS 先授权录屏，在`源`点 + 选`macOS 屏幕采集`。此源使用 ScreenCaptureKit，在支持的系统中通过`方式`选择`显示器采集`、`窗口采集`或`应用程序采集`。

2. 采集整屏时选`显示器`，可开启`在采集中隐藏 OBS`。采集单个应用时指定`应用`。macOS 13 及以上先查看混音器是否已有声音，再决定是否另加音频源。

3. Windows 用`显示器采集`选择屏幕，用`窗口采集`选择单个窗口。`采集方式`先用`自动`。硬件加速画面可试`新版 (WGC)`，旧窗口可试`旧版 (BitBlt)`。

![分别采集所有窗口、应用 A 的两个窗口或其中一个](./assets/diagram.svg)

4. Windows 图形采集使用 WinRT，OBS 31 中显示为`Windows 10 (1903或更新版本)`。文档标题会变化时，`窗口匹配优先级`可回退到匹配可执行程序，也可能选到同程序的其他窗口。

5. Linux 的 Wayland 环境可用`屏幕采集(PipeWire)`调出系统选择器。X11 可选`显示器采集 (XSHM)`与`窗口采集 (Xcomposite)`。
