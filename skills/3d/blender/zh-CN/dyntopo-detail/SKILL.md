---
name: blender-dyntopo-detail
title: "动态拓扑的细化方式与细节单位"
description: "按笔刷、像素或物体空间指定细节，控制边线细分与塌陷时机。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["动态拓扑", "雕刻模式", "恒定细节", "细节批量填充"]
sources:
  - title: "Blender 4.5 · 动态拓扑"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/sculpting/tool_settings/dyntopo.html"
  - title: "Blender 4.5 · 重构网格"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/sculpting/tool_settings/remesh.html"
---

# 动态拓扑的细化方式与细节单位

动态拓扑在雕刻时重划笔刷范围内的三角面，会改变顶点索引，可能破坏 UV。

- 在 **雕刻模式 → 顶栏 → 动态拓扑** 勾选开关，展开旁边的设置。悬停网格按 **R** 预览细节。

- **相对细节** 按屏幕像素计，减小像素值或拉近视图可获得更细三角面。**笔刷细节** 按笔刷半径百分比计算。

- **恒定细节** 使用物体空间。分辨率越高，边越短，视图缩放不影响密度。用吸管匹配现有区域。

![笔刷经过时的网格细化](./assets/controls.svg)

- 选 **细分边线** 只加细节，**塌陷边线** 只简化，**细分塌陷** 随笔刷同时增减密度。

- 恒定或 **手动细节** 下用 **F3 → 细节批量填充** 统一网格密度。**Ctrl+R** 在动态拓扑开启时执行此操作，关闭时执行体素重构。
