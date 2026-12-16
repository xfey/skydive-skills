---
name: premiere-pro-caption-streams
title: "字幕导出：嵌入流、SCC、MCC 与 SRT"
description: "根据字幕轨道标准选择兼容的嵌入流和独立字幕文件格式。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["字幕导出", "CEA-608", "CEA-708", "SCC", "MCC", "SRT"]
sources:
  - title: "在 Premiere 中导出字幕轨道"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-caption-tracks.html"
  - title: "在 Premiere Pro 中导出字幕"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-captions.html"
  - title: "Premiere 支持的字幕文件格式"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-captions/supported-file-formats-for-captions.html"
---

# 字幕导出：嵌入流、SCC、MCC 与 SRT

轨道格式、活动轨道及输出封装共同决定导出列表中的可选字幕流。

1. 按 **Cmd+M**（Windows **Ctrl+M**），选输出**格式**，打开**字幕 > 导出选项**。切换格式后查看**字幕轨道**列表。

2. **嵌入到导出文件**要求封装与字幕类型兼容。支持 CEA-608、CEA-708 各通道，OP-47 仅支持一条流。

3. 选**创建独立字幕文件**。SCC 接受 608 轨道，MCC 接受 608 和 708 并可携带多条流。格式会筛选可用轨道。

![独立文件格式与可用字幕流](./assets/controls.svg)

4. 每个 SRT 只保存一条流。多轨启用时默认选编号最小的活动轨，分语言导出时需明确选择各轨。

5. 只导出字幕时打开**窗口 > 文本 > 字幕 > … > 导出**。定时字幕选 SRT，表格选 CSV，纯文稿选文本文件。
