---
name: final-cut-pro-prores-raw
title: "色彩校正前的 ProRes RAW 解码"
description: "在调色前设置 RAW 解释、白平衡及转换路径。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["ProRes RAW", "RAW 到 Log", "ISO"]
sources:
  - title: "Apple · 调整 ProRes RAW 摄像机设置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver3eb60032c/mac"
  - title: "Apple · 使用内建摄像机 LUT 对 ProRes RAW 视频进行色彩校正"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver5d55de8fd/mac"
  - title: "Apple · 无需 LUT 直接校正 ProRes RAW 视频的色彩"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver0f06b3329/mac"
---

# 色彩校正前的 ProRes RAW 解码

可用的解码控制取决于录制设备及其元数据。

1. 选择 ProRes RAW 源片段。在信息检查器（**⌘4**）点按“修改 ProRes RAW 设置”。内建转换选“标准”处理。

2. 区分拍摄 ISO 与可调整的 ISO。支持的片段可用曝光补偿向上或向下微调最多一档。

![RAW 转 Log 流程，RAW 解码、RAW 到 Log、摄像机 LUT、调色](./assets/diagram.svg)

3. 如有“拍摄时白平衡”，取消勾选即可调整色温。先改解码参数，让后续显示转换和调色接收调整后的数据。

4. Log 流程中选择“RAW 到 Log”配置及对应摄像机 LUT。直接在线性空间调色时，将“RAW 到 Log”和“摄像机 LUT”均设为“无”。
