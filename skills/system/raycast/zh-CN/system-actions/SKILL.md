---
name: raycast-system-actions
title: "锁屏、睡眠与切换 Mac 系统状态"
description: "按作用范围选择系统操作，例如只让显示器休眠，或直接指定输出音量。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["System Actions", "Sleep", "Toggle Bluetooth", "Set Volume", "系统与扩展"]
sources:
  - title: "System Commands · Raycast Manual"
    url: "https://manual.raycast.com/system-commands"
  - title: "Deeplinks · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/deeplinks"
---

# 锁屏、睡眠与切换 Mac 系统状态

按作用范围选择系统操作，例如只让显示器休眠，或直接指定输出音量。

1. 在主搜索按名称查找 **System Actions** 命令。**Lock Screen** 锁定会话，**Sleep Displays** 仅让显示器休眠，**Sleep** 让整台 Mac 睡眠。

2. 运行 **Toggle System Appearance** 切换浅色和深色。**Toggle Hidden Files** 切换访达中的隐藏文件显示，文件搜索的索引设置另行控制。

3. **Toggle Bluetooth** 开关蓝牙。关闭后，已连接的蓝牙键盘或鼠标也会断开。

![Lock Screen → 锁定当前会话 · Sleep Displays → 仅显示器休眠 · Sleep → 整台 Mac 睡眠](./assets/diagram.svg)

4. **Toggle Mute** 切换扬声器静音。**Turn Volume Up** 与 **Turn Volume Down** 逐级调节，**Set Volume** 可输入数值，**Set Volume to 50%** 直接调到一半。

5. 用 **Open Trash** 查看废纸篓内容，**Empty Trash** 会永久删除其中的项目。常用开关可用 `⌘K → Configure Command → Set Hotkey` 绑定按键。

6. 需要视觉反馈时，Mac v1 手册给出的 Confetti 特效地址为 `raycast://confetti`，可从浏览器或「快捷指令」打开。
