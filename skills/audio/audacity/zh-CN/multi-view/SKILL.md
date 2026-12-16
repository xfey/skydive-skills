---
name: audacity-multi-view
title: "多视图布局与联动选区"
description: "在同一轨上下显示波形和频谱图，交换顺序，改变时间范围时保留频率边界。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["多视图", "频谱图", "波形"]
sources:
  - title: "Audacity Manual · Multi-view"
    url: "https://manual.audacityteam.org/man/multi_view.html"
  - title: "Audacity Manual · Spectrogram View"
    url: "https://manual.audacityteam.org/man/spectrogram_view.html"
  - title: "Audacity Manual · Spectral Selection and Editing"
    url: "https://manual.audacityteam.org/man/spectral_selection.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 多视图布局与联动选区

两个视图共用同一条音轨。分隔线只改变显示空间，不复制或混合采样。

1. 打开轨道面板的三点菜单。先选 `波形` 或 `频谱图`，再启用 `多视图`。原视图位于上方。

2. 出现双三角指针时拖分隔线调整比例。松开前按 Esc 取消。折叠后从轨道边缘向内拖可恢复显示。

3. 在分隔线最左侧等手形指针出现，上下拖动可交换视图。两侧对应的纵向标尺仍各自控制比例。

![多视图 上下等分，共用时段 两处同步，保留带宽 改选时段](./assets/diagram.svg)

4. 在频谱图框选后，波形同步显示时段。拖选波形可为新时段沿用原频段。`开关频谱选区`（**Q**，仅限 `完整`）在该频段与全频间切换。

5. 关闭 `多视图` 后保留上方视图。精调包络时可先把 `波形` 置顶，再关闭多视图，避免误拖分隔线。
