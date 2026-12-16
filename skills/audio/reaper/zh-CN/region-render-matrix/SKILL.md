---
name: reaper-region-render-matrix
title: "区域渲染矩阵与文件名通配符"
description: "勾选轨道与区域交叉点，为每个输出生成可区分的名称。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["区域渲染矩阵", "通配符", "分轨"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 422"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=422"
  - title: "REAPER Videos · 16. Rendering"
    url: "https://www.reaper.fm/videos.php#S5zSy-fOu2s"
---

# 区域渲染矩阵与文件名通配符

1. 划出时间选区后按 **⇧R**（**Shift+R**）建立区域。命名后打开 `File > Region Render Matrix`。

2. 点轨道行和区域列的交叉格。每个勾选格对应一路输出。需要完整混音的区域勾选 `Master mix`。

3. 右键可整行或整列分配。点 `Render…`，`Source` 选 `Region render matrix`。若各路要分别经过主控，选 `Via master`。

![四个已启用的输出](./assets/diagram.svg)

4. `Bounds` 设为 `All project regions` 可包含所有已勾选区域，`Selected regions` 可进一步限定。未勾选的轨道仍排除在外。

5. 在 `File name` 输入 `$region-$track-$filenumber[01]`。序号可区分重名文件。按 `Selected media items` 输出时用 `$item` 读取版本名。

6. 打开 `Wildcards > Wildcard help…` 并查看展开后的文件名。若没有 `$lufs` 或仍显示原文字串，保留文件序号，用 `Export HTML stats` 输出实测 LUFS-I。
