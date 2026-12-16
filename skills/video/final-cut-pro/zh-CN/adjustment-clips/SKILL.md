---
name: final-cut-pro-adjustment-clips
title: "调整片段的覆盖范围与版本切换"
description: "跨片段应用同一处理，让指定叠层保留原貌。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11.1+"
category: video
lang: zh-CN
os: [macos]
tags: ["调整片段", "角色", "复合"]
sources:
  - title: "Apple · 添加调整片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verfda63436e/mac"
  - title: "Apple · 更改片段效果顺序"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c7810/mac"
  - title: "Apple · 打开或关闭角色"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver5d6f2052d/mac"
  - title: "Apple · Final Cut Pro 发布说明"
    url: "https://support.apple.com/zh-cn/102825"
---

# 调整片段的覆盖范围与版本切换

调整片段只在自身覆盖的时间内处理下方合成结果。

1. 在 Final Cut Pro 11.1 或更高版本用 **R** 选时间线范围。选取“编辑 > 添加调整片段”（**⌥A**），修剪两端调整范围。

2. 选中透明片段，按 **⌘6** 添加校正或按 **⌘5** 拖入效果。各源片段先单独校正，再进入共同效果。

![效果向下覆盖，字幕 · 不受影响、调整片段、故事情节](./assets/diagram.svg)

3. 把字幕放在调整片段上方可保留字幕颜色。将调整片段移到字幕上方可一并处理。

4. 按 **V** 对照启用前后的合成结果。多版本可分别指定调整片段子角色，在“索引 > 角色”启用需要的一组。
