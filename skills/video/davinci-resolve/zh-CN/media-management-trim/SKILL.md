---
name: davinci-resolve-media-management-trim
title: "媒体管理的复制、转码与修剪余量"
description: "集中时间线所用素材，保留额外帧并选择是否让时间线重新链接到副本。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["媒体管理", "转码", "余量", "合并"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 994–1000"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=994"
---

# 媒体管理的复制、转码与修剪余量

媒体管理收集可继续剪辑的源素材。格式支持时修剪复制可保留原编码，转码则用指定编码生成媒体。

1. 按 **Shift+4** 到剪辑页，选 `文件 > 媒体管理 > 时间线`，勾选要收集的时间线并指定目标位置。选择整个项目可扩大收集范围。

2. 选 `复制` 保留编码，或选 `转码` 指定格式和编码。选择已用媒体时会复制所选时间线引用的完整源文件。

3. 选择修剪选项只保留已用区间与余量。**24 fps** 时两端各留 **12** 帧即各半秒，受源文件边界限制。

![两段源区间的独立余量与合并后保留的跨度](./assets/diagram.svg)

4. 启用将多个剪辑段合并为一个媒体文件的选项可合并同一素材的多次使用。相距较远的区间之间可能保留未用帧。

5. 勾选 `重新链接到新文件` 将所选时间线指向目标媒体。独立交接时关闭此项。不支持修剪的格式可能需要整文件复制。
