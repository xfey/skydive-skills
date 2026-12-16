---
name: logic-pro-automation-modes
title: "自动化的读取、触摸、锁定、写入与偏移"
description: "判断松开控制后的写入行为，用修剪或相对模式偏移已有自动化。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["触摸", "锁定", "写入", "修剪", "相对"]
sources:
  - title: "Apple · Logic Pro · 选取自动化模式"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb1a6ab26/mac"
  - title: "Apple · Logic Pro · 录制现场自动化"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb1a6c15d/mac"
---

# 自动化的读取、触摸、锁定、写入与偏移

自动化模式决定播放时何时开始覆盖曲线，以及松手后如何处理。

1. 按 **A**，打开轨道头的自动化模式菜单。`Read` 读取已有点。`Touch` 在操作控制时写入，松手后回到原曲线。

2. `Latch` 从首次移动开始写入，松开后保持最后数值直至停止。适合持续改变。

3. `Write` 会随播放头前进覆盖已启用的自动化，包括未触碰的参数。写完一遍切回 Read 播放结果。

![播放中松开推子](./assets/diagram.svg)

4. 对音量、声像或发送电平，先选 Touch 或 Latch，再次打开菜单选“修剪”。回到中央的控制会直接偏移原曲线。

5. “相对”可与 Touch、Latch 或 Write 配合。它为上述三类参数单独写入偏移曲线。可独立编辑，也可与绝对曲线整合。
