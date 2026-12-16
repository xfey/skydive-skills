---
name: wps-office-pdf-batch-print
title: "PDF 批量打印范围与缩放"
description: "逐文件设页码范围，统一打印机、双面与标注输出。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS PDF", "批量打印", "文件 A", "文件 B", "队列"]
sources:
  - title: "WPS PDF 批量打印功能使用指南"
    url: "https://help.wps.cn/c/pdf-dy/2080534321797812225"
  - title: "Guide to Using Batch Print Feature in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2082642116536102914-guide-to-using-batch-print-feature-in-wps-pdf-for-mac"
---

# PDF 批量打印范围与缩放

在 Mac 或 Windows 的 WPS PDF 选 `工具 > 批量打印`，添加 PDF 到任务列表。批量功能可能需要会员。

1. 在各文件的打印页面范围填 `1-5` 表示连续五页，`1,3,5` 表示三张指定页。每个文件单独计数。

2. 打开 **批量打印设置**，指定打印机、纸张、方向、双面与逐份打印。多份时逐份打印按完整套数排列。

![文件 A · 文件 B · 队列](./assets/pdf-batch-print.svg)

3. 实际大小保持尺寸，适应可打印区域会缩放页面，缩小过大页面则保留小页面的原尺寸。

4. 选择是否输出标注。Windows 点 **应用于全部PDF文档** 可统一队列设置，个别文件有例外时应在打印前单独调整。
