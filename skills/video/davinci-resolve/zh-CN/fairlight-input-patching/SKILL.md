---
name: davinci-resolve-fairlight-input-patching
title: "Fairlight 输入分配、录音待命与监听"
description: "将硬件输入分配给轨道声道，选择待命、播放与录音时的监听源。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["分配输入输出", "轨道输入", "录音待命", "输入监听"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3753–3757"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3753"
---

# Fairlight 输入分配、录音待命与监听

分配决定声音进入哪条轨道，录音待命选择要写入的轨道。输入监听方式单独决定监听内容。

1. 按 **Shift+7** 到 Fairlight 页，选 `Fairlight > 分配输入/输出`，源选 `音频输入`，目标选 `轨道输入`。选择物理通道和单声道目标，点击 `分配`。

2. 立体声按左右顺序分配两个输入。点击目标轨道头或调音台通道的 **R**。待命期间尚未写入录音。

3. 在 `Fairlight` 的输入监听方式中，输入（Input）持续监听实时信号。自动（Auto）在停止时监听待命输入，播放时监听轨道内容。

![物理输入经轨道分配与待命录制成媒体](./assets/diagram.svg)

4. 录音（Record）模式只在录制过程中监听输入。声卡已开启直接监听时，避免同时监听有延迟的软件返回。

5. 按 **Shift+9** → `采集和播放 > 采集` 设置片段保存位置。选择媒体夹，定位播放头，点走带控制的录音按钮，按 **空格** 停止录音。
