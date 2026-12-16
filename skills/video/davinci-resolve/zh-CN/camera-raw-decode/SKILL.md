---
name: davinci-resolve-camera-raw-decode
title: "Camera RAW 解码覆盖与 BRAW 边车元数据"
description: "设置项目解码默认值，按片段覆盖白平衡和曝光，并区分项目调色数据与外部边车文件。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Camera RAW", "BRAW", "解码", "边车文件"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3052–3057"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3052"
---

# Camera RAW 解码覆盖与 BRAW 边车元数据

RAW 解码先于调色节点图。可用参数取决于摄影机格式，已渲染的普通视频无法再调传感器解码参数。

1. 按 **Shift+9** → `Camera RAW`，选择相应 RAW 配置。为该格式设定项目解码方式，支持时可沿用摄影机元数据。

2. 按 **Shift+6** 到调色页选择 RAW 片段，打开 `Camera Raw`，将解码方式设为 `片段` 以覆盖项目设置。切回 `项目` 可恢复共用的解码方式。

3. 处理 BRAW 时用自定义白平衡调色温与色调，曝光按档位调整。在依据解码后颜色做二级选区前先设好这些参数。

![BRAW 元数据在调色节点之前送入解码器](./assets/diagram.svg)

4. 与 **.braw** 同目录的对应 **.sidecar** 可覆盖内嵌外观元数据。转移这些设置时一起复制两个文件。

5. 点击 `更新边车文件`（Update Sidecar）会将解码设置写到项目外，可能覆盖已有边车元数据。调色节点图另存于项目中。
