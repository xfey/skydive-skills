---
name: davinci-resolve-xml-aaf-roundtrip
title: "XML 与 AAF 套底及往返交付预设"
description: "用交换文件引用的媒体或预载原片套底，并为画面或声音后期生成回传文件。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["XML", "AAF", "套底", "Premiere", "Avid", "Pro Tools"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1178–1182, 1193, 4041–4042"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1178"
---

# XML 与 AAF 套底及往返交付预设

XML 与 AAF 描述剪辑决定。回传预设决定新交换文件引用哪些渲染媒体。

1. 在剪辑页按 **Shift+Cmd+I**（Windows **Shift+Ctrl+I**），或右键点击媒体池 → `时间线 > 导入 > AAF/EDL/XML/DRT/ADL/OTIO`。核对序列、帧率与起始时间码。

2. 勾选 `自动将源片段导入媒体池` 按引用路径导入。原片已入库时取消勾选，指定要搜索的媒体夹。

3. 按卷名、文件名与源时间码解决重复匹配。对照离线参考片检查变速、转场和变换。原剪辑软件中不兼容的效果需先渲染。

![画面与声音交换预设及对应输出文件类型](./assets/diagram.svg)

4. 按 **Shift+8** 到交付页。画面回传选 `Premiere XML` 或 `Avid AAF`。保留独特文件名，在视频高级设置指定余量后渲染时间线。

5. 声音后期选 `Pro Tools`。将预设自动生成的 AAF 与渲染音频、参考视频一起交付。另行导出的时间线 AAF 可能仍引用原文件。
