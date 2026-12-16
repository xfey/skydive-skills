---
name: davinci-resolve-replace-fit-to-fill
title: "替换与适配填充的剪辑点对齐"
description: "保持原速对齐两个播放头，或让标记的源区间变速适配固定的时间线范围。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["替换", "适配填充", "三点剪辑", "四点剪辑"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 836–840"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=836"
---

# 替换与适配填充的剪辑点对齐

两种操作均保留后续切点。替换将指定源帧对齐时间线位置，适配填充通过改变速度对齐两端。

1. 按 **Shift+4** 到剪辑页，将源片段载入源检视器，只启用所需的视频与音频目标轨道。按 **Option+X**（Windows **Alt+X**）清除当前检视器的入出点。

2. 做 `替换` 时清除两侧标记。源播放头停在同步帧，时间线播放头停在片段内的目标位置。按 **F11** 替换该段。

3. 源同步帧前后需有足够素材覆盖目标。用 **I**、**O** 在时间线上标记较短区间可限制替换范围。

![播放头对齐与按时长适配的 150% 变速示例](./assets/diagram.svg)

4. 四点剪辑时在两个检视器分别设入出点。选 `编辑 > 适配填充` 或按 **Shift+F11**。指定的源范围会填满时间线标记区间。

5. **速度 = 源时长 ÷ 目标时长 × 100%**。三秒素材填入两秒区间，速度为 **150%**。帧率不同时按秒计算。
