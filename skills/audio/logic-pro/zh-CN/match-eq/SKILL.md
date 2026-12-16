---
name: logic-pro-match-eq
title: "匹配均衡器的频谱学习与校正深度"
description: "学习两条频谱，计算差值并缩放或反转校正曲线。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["匹配均衡器", "参考学习", "当前学习", "平滑"]
sources:
  - title: "Apple · Logic Pro · 匹配均衡器参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef1edbd51/mac"
  - title: "Apple · Logic Pro · 使用匹配均衡器"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef1edc5c5/mac"
---

# 匹配均衡器的频谱学习与校正深度

匹配均衡器比较平均频谱平衡。参考是期望的频谱，当前是待处理信号。

1. 在目标通道插入 `音频效果 > 均衡器 > 匹配均衡器`。将参考音频文件拖到“参考学习”进行离线分析。

2. 点按“当前学习”，播放目标中可比较的段落，结束后停止学习。一次只有一个学习按钮可以采集音频。

3. 点按均衡曲线的“相符”。当前频谱高于参考的部分会衰减，低于参考的部分会提升。

![单一频率的频谱差值](./assets/diagram.svg)

4. 提高“平滑”减少单独音符形成的狭窄起伏。降低“应用”只转移部分差值，例如 50% 应用一半分贝校正量。

5. “应用”超过 100% 会夸大校正量，负值反转峰谷。切换“相符”可与平直响应比较并保留学习的频谱。
