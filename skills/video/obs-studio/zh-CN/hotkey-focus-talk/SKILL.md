---
name: obs-studio-hotkey-focus-talk
title: "快捷键焦点与按住讲话的延时"
description: "区分编辑快捷操作和全局热键，调整松键后的麦克风延时。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["快捷键", "快捷键与窗口焦点", "按住讲话", "按住静音"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/zh-cn/kb/keyboard-shortcuts"
  - title: "macOS Permissions Guide"
    url: "https://obsproject.com/zh-cn/kb/macos-permissions-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 快捷键焦点与按住讲话的延时

编辑快捷操作作用于当前选择。自定义快捷键还能在其他应用获得焦点时触发动作。

1. 进入`设置 > 快捷键`，点击动作输入框再按组合键。用 + 增加绑定，用`按快捷键筛选`排查冲突。

2. 把`开始录制`与`停止录制`绑定同一按键可来回切换。希望重复按下仍保持目标状态时，分配两个键。

3. 在`设置 > 高级 > 快捷键与窗口焦点`中选`任何时候都开启快捷键`可后台操作，选`主窗口失去焦点时禁用快捷键`则仅前台可用。macOS 后台使用需授予`输入监控`权限，Wayland 可能限制全局快捷键。

![松键后讲话与静音状态分别延续 200 毫秒](./assets/diagram.svg)

4. 在`设置 > 音频`为输入勾选`开启按住讲话`或`开启按住静音`，再到`快捷键`绑定对应动作。按住时前者放行声音，后者静音。

5. `按住讲话延时`或`按住静音延迟`会在松键后延续相应状态。讲话延时设为 200 ms，松键后仍可保留尾音。
