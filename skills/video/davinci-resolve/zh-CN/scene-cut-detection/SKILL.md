---
name: davinci-resolve-scene-cut-detection
title: "场景剪切探测的阈值与剪切点筛选"
description: "按置信度峰值拆分扁平视频，导入前剔除误判并补上漏切点。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["场景剪切探测", "媒体存储器", "剪去", "剪切点列表"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 457–464"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=457"
---

# 场景剪切探测的阈值与剪切点筛选

媒体页的场景探测窗口在导入前划分源区间。Studio 也能直接探测已剪入时间线的画面。

1. 按 **Shift+2** 到媒体页，在 `媒体存储器` 中右键点击文件 → `场景剪切探测`。点 `自动场景探测`，每根竖线代表一个候选切点。

2. 上拖置信度横线排除较低峰值，下拖可找回变化较小的切点。快速运动也可能产生高峰。

3. 在剪切点列表选候选点。硬切时左检视器显示前段末帧，中间与右侧应显示相似的后段头两帧。

![虚线阈值以上的候选点进入剪切点列表](./assets/diagram.svg)

4. 用 **I** 和 **O** 圈出叠化处的密集误判，点 `剪去`。对残留误判点 `删除`，在漏切后的第一帧点 `添加`。

5. 点击 `将剪切的片段添加到媒体池` 导入引用同一文件的多个区间。Studio 中也可在时间线选片段后用 `时间线 > 探测场景剪切` 直接拆分。
