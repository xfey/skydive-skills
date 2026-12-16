---
name: final-cut-pro-retime-rate
title: "自定义速度、波纹与保留音高"
description: "计算匀速变速后的时长，控制后续片段是否移动。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["重新定时编辑器", "自定义速度", "保留音高"]
sources:
  - title: "Apple · 更改片段速度"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver40b00150/mac"
  - title: "Apple · 在重新定时片段中保留音高"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb6aca45d/mac"
  - title: "Apple · 还原速度变化"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver15f864aa/mac"
---

# 自定义速度、波纹与保留音高

输出时长等于源时长除以速度倍数。

1. 选择时间线片段并按 **⌘R**。向右拖动重新定时控制柄可减速，向左拖动可加速。

2. 在检视器下方的“重新定时”菜单中选“自定义”。输入“速率”或“时间长度”。四秒素材按 50% 播放占八秒，按 200% 播放占两秒。

![四秒源素材，八秒、四秒、两秒](./assets/diagram.svg)

3. 勾选“波纹”让后续片段随动。取消勾选会保持后续位置，扩展范围受可用空间限制。

4. 启用“重新定时 > 保留音高”维持音调。关闭后音高随速率变化。

5. **⌘R** 隐藏编辑器并保留速率，**⌥⌘R** 还原所选部分的重新定时。
