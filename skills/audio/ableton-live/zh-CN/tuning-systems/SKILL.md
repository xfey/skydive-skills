---
name: ableton-live-tuning-systems
title: "Scala 律制与逐轨绕过调律"
description: "载入微分音律制，重排已有 MIDI 音符并校准参考频率。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["调律", "律制", "Scala", "MPE"]
sources:
  - title: "Ableton · Live 12 · 使用调律功能"
    url: "https://www.ableton.com/zh-cn/live-manual/12/using-tuning-systems/"
---

# Scala 律制与逐轨绕过调律

律制改变整个 Set 的音高映射。载入后 Clip 和控制栏的音阶选择器会隐藏。

1. 双击浏览器【调律】中的文件，或把 `.scl`、`.ascl` 拖入调律视窗。律制会随 Set 保存。

2. 默认情况下音符留在原行，实际频率随律制改变。将鼠标悬停在钢琴卷帘上，可在状态栏查看音高和频率。

3. 载入前启用【选项 > 加载律制后重新调律 Set】，可尽量接近原音高。重叠音符映射到同一行时，可能缩短或丢失其中一个。

![音符位置与实际频率](./assets/diagram.svg)

4. 用 `Octave` 和 `Note` 指定参考音，再调节 `Ref. Pitch/Freq` 改变实际调律频率。

5. 用 `Bypass Tuning` 让指定 MIDI 轨道绕过调律。支持 MPE 的插件需将弯音范围设为 **48 个半音**。
