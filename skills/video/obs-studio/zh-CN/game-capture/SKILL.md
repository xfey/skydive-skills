---
name: obs-studio-game-capture
title: "Windows 游戏采集的目标匹配"
description: "按全屏、指定窗口或快捷键选取目标，控制浮窗和采集帧率。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["游戏采集", "模式", "限制采集帧率"]
sources:
  - title: "Game Capture Setup Guide"
    url: "https://obsproject.com/zh-cn/kb/game-capture-setup-guide"
  - title: "Game Capture Source"
    url: "https://obsproject.com/zh-cn/kb/game-capture-source"
  - title: "OBS Studio · win-capture · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-capture/data/locale/zh-CN.ini"
  - title: "OBS Studio · mac-capture · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-capture/data/locale/zh-CN.ini"
---

# Windows 游戏采集的目标匹配

Windows 的`游戏采集`直接获取游戏渲染帧。macOS 可用`macOS 屏幕采集`，Linux 可用桌面或窗口采集。

1. 在`源`点 + 加入`游戏采集`，打开`模式`。`采集全屏应用程序`跟随全屏应用。独占全屏程序失去焦点后可能暂停渲染。

2. 窗口化或无边框游戏选`采集特定窗口`，指定`窗口`。多个窗口共用可执行程序时，把`窗口匹配优先级`限定为`窗口标题必须匹配`。

3. 使用`用快捷键采集前台窗口`时，到`设置 > 快捷键`绑定`采集前台窗口`和`停止采集`。先让目标获得焦点，再按采集键。

![Windows 游戏采集的三种目标选择方式](./assets/diagram.svg)

4. 游戏帧率高于 OBS 时，`限制采集帧率`可减少重复采集。游戏自身的渲染帧率仍需单独限制。

5. 需要录入浮窗时启用`采集第三方浮窗 (如 Steam)`。应用无法挂接时，可尝试`窗口采集`配合 Windows 图形采集。
