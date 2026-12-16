---
name: obs-studio-mixer-mono-sync
title: "混音器增益、单声道、平衡与同步偏移"
description: "把单侧麦克风信号置中，通过录制的同步事件计算毫秒偏移。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["混音器", "单声道", "平衡", "同步偏移"]
sources:
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/zh-cn/kb/audio-mixer-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 混音器增益、单声道、平衡与同步偏移

`编辑 > 高级音频设置`中每个源占一行。取消`仅活动源`可在编辑集合时查看未激活的输入。

1. 观察`混音器`左右电平。可输入`音量`或拖动推子。推子 **0 dB** 表示原增益，电平表达到 **0 dBFS** 则数字余量已用尽。

2. 立体声输入中只有一侧麦克风有声时勾选`单声道`。缩混会合并声道后送往两侧，极性相反的信号可能相消。

3. 保留立体声时，`平衡`可衰减一侧，无法补出缺失声道。改变缩混方式后重新读取峰值。

![提前的声音脉冲后移 100 毫秒，与画面对齐](./assets/diagram.svg)

4. 在录像中比较可见撞击和声音波形。若声音提前 n 帧，在`同步偏移`中输入 **+1000n/帧率** 毫秒。30 fps 下提前 3 帧即 +100 ms。

5. 声音较晚时用`渲染延迟`延迟提前的视频。固定偏移只校正恒定时差。若偏差逐渐增大，应检查时钟或时间戳。
