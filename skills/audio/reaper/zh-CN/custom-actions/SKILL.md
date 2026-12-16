---
name: reaper-custom-actions
title: "自定义动作与 SWS 循环动作"
description: "每次执行完整命令序列，或让同一按键逐次切换步骤。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["自定义动作", "循环动作", "SWS", "撤销"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 307"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=307"
  - title: "REAPER Videos · Custom Actions"
    url: "https://www.reaper.fm/videos.php#15Evzb7rWCo"
  - title: "SWS Extension · Cycle Actions"
    url: "https://www.sws-extension.org/"
---

# 自定义动作与 SWS 循环动作

1. 按 **?** 选 `Main`，点 `New action… > New custom action…`。在 `Custom action name` 填写动作名称。

2. 筛选左侧列表，双击动作加入右侧。拖动排序。每条命令会沿用上一步留下的光标、选区和模式。

3. 要临时切换模式，可在编辑前明确指定模式，编辑后指定结束状态。连续两次切换能还原初态，但中间模式取决于初态。

![完整执行与分步执行](./assets/diagram.svg)

4. 启用 `Consolidate undo points` 合并撤销记录。确认后选中该动作，用 `Add…` 分配快捷键。每次按键都执行完整列表。

5. 安装可选 SWS 扩展后打开 `Extensions > Cycle Action editor`。在左栏右键选 `Add cycle action`，从动作列表把命令加入右栏。

6. 用 `Add step` 分隔命令组。点 `Apply` 后回到 REAPER 为注册的动作绑定按键。每次执行一步，末步结束后回到第一步。
