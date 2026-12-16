---
name: davinci-resolve-elastic-wave-retiming
title: "弹性声波保音高变速"
description: "固定两侧时间点，移动中间瞬态，在保持音高的前提下局部伸缩音频。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["弹性声波", "时间点", "人声", "通用"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3923–3926"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3923"
---

# 弹性声波保音高变速

弹性声波改变相邻时间点间的时长。移动一个点会拉长一侧区间并压缩另一侧。

1. 按 **Shift+7** 到 Fairlight 页，右键点击音频片段 → `弹性声波`。对白与演唱选人声（Voice），音乐或音效选通用（General Purpose）。

2. 按住 **Cmd**（Windows **Ctrl**）点击波形，在待调整区域前后各加一个固定点。再在目标瞬态上加第三点。

3. 中间点右移，左段减速、右段加速。左移则相反。两端固定点之外的声音保持原位置。

![向右移动时间点拉长左段并压缩右段](./assets/diagram.svg)

4. 把 **200 毫秒** 拉到 **250 毫秒**，播放速度为 **200 ÷ 250 = 80%**。扩大固定点间距可分摊较大的时差。

5. 右键点击时间点选移除速度关键帧可单独删除。右键点击片段选重置速度曲线可清空全部。关闭叠加控件会保留变速。
