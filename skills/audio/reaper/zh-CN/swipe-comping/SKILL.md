---
name: reaper-swipe-comping
title: "滑选合成与区域同步"
description: "滑选源分道片段合成新分道，微调衔接并处理失去同步的区域。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["选编", "合成区域", "固定分道"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 171"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=171"
  - title: "REAPER Videos · Track Lanes & Comping"
    url: "https://www.reaper.fm/videos.php#QKql5MD-dCA"
---

# 滑选合成与区域同步

1. 在已有多遍录音的 `Fixed item lanes` 轨道上右键点分道按钮。在 `Comping` 下选 `Comp into new empty lane` 创建目标分道。

2. 在源分道上按住左键划过要用的片段。高亮的合成区域为目标分道提供这一段内容，原素材留在原处。

3. 在另一条分道上划过相同时间范围的一部分，即可局部替换。拖动相邻区域的共用边界可移动交接点。

![滑选到 C1](./assets/diagram.svg)

4. 双击目标分道按钮切换合成模式。关掉后即可直接编辑合成道对象，避免划出新区域。

5. 直接改动合成道可能使区域失去同步。改选其他版本前，可右键点合成区域，选 `Comping > Copy edited media items to new lane and re-comp` 把修改保存在新源分道。

6. 要保留另一套选编，右键点分道按钮并选 `Comp into new copy of this lane`。两套合成各有自己的分界点。
