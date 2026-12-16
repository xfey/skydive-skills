---
name: final-cut-pro-replace-retime
title: "替换编辑与重新定时适配"
description: "替换整个片段，按需保留源节奏或目标时长。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["替换", "从开头替换", "重新定时"]
sources:
  - title: "Apple · 替换片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4e2fcf0/mac"
  - title: "Apple · 更改片段速度"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver40b00150/mac"
---

# 替换编辑与重新定时适配

把浏览器所选范围拖到时间线片段中间，待目标出现白色外框后松开。

1. 选取“替换”（**⇧R**），按原速使用完整范围。所选时长不同会使后续片段随之移动。

2. “从开头替换”（**⌥R**）从源入点开始取与目标等长的内容。入点后需有足够媒体。

![六秒素材放入四秒区间，从开头、从结尾、重新定时适配](./assets/diagram.svg)

3. “从结尾替换”从源出点倒推。需要让源尾帧落在原剪切点时使用此项。

4. “使用重新定时替换以适合”将源两端映射到目标两端。速率等于源时长除以目标时长再乘 100%。

5. 把六秒素材放进四秒位置会得到 **150%**。按 **⌘R** 查看结果速率。
