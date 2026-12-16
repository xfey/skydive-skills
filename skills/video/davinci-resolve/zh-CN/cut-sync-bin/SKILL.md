---
name: davinci-resolve-cut-sync-bin
title: "快编页同步媒体夹与按时间码源媒体覆盖"
description: "同步各机位素材，在连续底层剪辑上按同步位置叠加其他机位。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["快编", "同步媒体夹", "源媒体覆盖", "摄影机编号"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 563–564, 570–574"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=563"
---

# 快编页同步媒体夹与按时间码源媒体覆盖

源媒体覆盖按重叠源时间码或已保存的同步关系放置片段，保留下层完整剪辑。

1. 在快编页（**Shift+3**）将机位放在同一媒体夹。在元数据中为每台摄影机指定不同的摄影机编号，同一机位各段沿用同一编号。

2. 时钟不一致时打开媒体池的 `同步片段` 窗口。有共同录音选音频，有对应标记选入点。点击同步，修正偏移后点击保存同步。

3. 先将底片剪到轨道 1。在片段内停下并点击 `同步媒体夹`。检视器显示该时刻可用机位。启用 `仅视频` 保留底层音频。

![按源时间码叠加机位 B，机位 A 声音连续](./assets/diagram.svg)

4. 点击机位。入点对应当前时间线位置，默认选取五秒。按 **O** 重设出点，点击 `源媒体覆盖`。

5. 按时间码直接放置时只标记源范围，清除时间线入出点。若没有重叠时间码，源媒体覆盖无法定位素材。
