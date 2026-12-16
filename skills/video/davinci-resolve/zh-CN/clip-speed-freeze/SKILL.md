---
name: davinci-resolve-clip-speed-freeze
title: "更改片段速度、倒放与冻结帧"
description: "设置恒定速度与波纹时长，区分整段冻结和局部定格。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["更改片段速度", "波纹", "冻结帧", "倒放"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1071–1076"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1071"
---

# 更改片段速度、倒放与冻结帧

固定源区间按非零恒速播放时，**新时长 = 原时长 × 100 ÷ 速度百分数的绝对值**。200% 时，96 个时间线帧缩为 48 帧。

1. 按 **Shift+4** 到剪辑页，选中片段 → `片段 > 更改片段速度`。输入速度或时长。反向速度改变方向，`音调校正` 补偿关联音频的音高变化。

2. 勾选波纹序列（Ripple Sequence）使后续剪辑随时长差移动。关闭则保留后续切点，可能限制片段延长。

3. 要将整个片段定格，停在目标帧，按 **Shift+R** 或选 `片段 > 冻结帧`。修剪片段设置定格时长。

![整段冻结与两段运动之间的水平源帧曲线](./assets/diagram.svg)

4. 要在运动中局部定格，按 **Cmd+R**（Windows **Ctrl+R**）→ 百分比菜单 → `冻结帧`。两个速度点包围 0% 段。

5. 拖动第二个边界改变定格长度。取消整段冻结时重新打开更改片段速度，取消勾选冻结帧。
