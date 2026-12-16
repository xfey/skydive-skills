---
name: reaper-automation-modes
title: "自动化模式与松手行为"
description: "判断已预备包络何时开始写入，以及松开推子后保留哪些变化。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["微调读取", "触摸", "锁定", "写入"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 365"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=365"
  - title: "REAPER Videos · Best Ways to Switch Automation Modes"
    url: "https://www.reaper.fm/videos.php#JHGGZiXUnqI"
---

# 自动化模式与松手行为

1. 右键点轨道自动化按钮选模式。左键点开包络列表，为要录制的参数启用写入预备。

2. `Trim/Read` 播放包络，推子可另加固定偏移。`Read` 让控件随自动化移动。两者都不会录入新曲线。

3. 在 `Touch` 下按 **空格** 播放，移动已预备的控件。松手后返回原曲线。没有触摸感应的硬件响应可能不同。

![中点松开推子](./assets/diagram.svg)

4. `Latch` 从首次调整开始写入，松手后继续写最后的值，直到停止或解除锁定。

5. `Latch Preview` 暂存修改值供试听，暂不写入节点。另用写入动作把预览提交到指定范围。

6. `Write` 从播放开始覆盖所有已预备包络，包括未碰过的控件。停止后检查模式，切回 `Read` 或 `Trim/Read` 回放。
