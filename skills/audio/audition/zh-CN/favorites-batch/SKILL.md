---
name: audition-favorites-batch
title: "收藏夹宏录制与批处理导出"
description: "录制可复用的波形操作，使用同一导出设置转换多个文件夹中的素材。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["收藏夹", "批处理", "导出设置"]
sources:
  - title: "在 Audition 中保存和导出音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "Adobe Audition 中已修正的问题 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/introduction/fixed-issues.html"
  - title: "Adobe Audition CC Help and Tutorials (2015)"
    url: "https://helpx.adobe.com/archive/en/audition/cc/2015/audition_reference.pdf"
---

# 收藏夹宏录制与批处理导出

收藏夹记录处理步骤。批处理负责文件列表、命名规则、目标位置及采样转换。

1. 在波形中选`收藏夹 > 开始录制收藏夹`。依次应用效果、淡化或振幅调整，选**停止录制收藏夹**并命名。

2. 单个效果可用效果对话框的星标保存参数。需要处理整份文件时，在依赖选区的操作前加入 **⌘A**（Ctrl+A）全选。

![添加文件 · 多个源文件夹 · 收藏夹 · 录制的操作 · 导出 · 命名 · 格式 · 采样率](./assets/diagram.svg)

3. 打开`窗口 > 批处理`，从各文件夹**添加文件**。`文件 > 将所有音频另存为批处理`可加入打开的文件。选择录好的**收藏夹**操作。

4. 开启**导出**生成新文件。在**导出设置**指定前后缀或模板及**位置**。要分别写回各源目录，选择与源文件相同的位置。

5. 设**格式**和**采样类型 > 更改**。**新建采样类型**可逐文件预览转换结果。点**运行**。关闭导出时处理的是现有文件。
