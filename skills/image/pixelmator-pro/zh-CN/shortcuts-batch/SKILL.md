---
name: pixelmator-pro-shortcuts-batch
title: "快捷指令批处理与 HDR 转换"
description: "串联 Pixelmator Pro 操作，通过 PXD 中间格式传递 HDR 并分别保存。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["快捷指令", "转换图像", "HDR", "批处理"]
sources:
  - title: "Automate tasks in Pixelmator Pro"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/pixelmator-pro-basics/automate-tasks-in-pixelmator-pro"
  - title: "Working with HDR images using Shortcuts"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/working-with-hdr-images-using-shortcuts"
  - title: "Working with HDR content in Pixelmator Pro"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/working-with-hdr-content-in-pixelmator-pro"
---

# 快捷指令批处理与 HDR 转换

1. 在 Mac 的“快捷指令”中按 `⌘N` 新建快捷指令。在操作库搜索 Pixelmator Pro。需要其格式选项时选该应用提供的转换操作。

2. 添加“选择文件”并允许多选，或从访达接收文件。逐个命名时将处理和存储放在“重复每一项”内，以重复项目为输入。

3. 单次转换图像时可能因缺少明确的 HDR 输出开关而丢失 HDR。要保留 HDR，先将输入转换为 PXD。

![输入文件 / 载入 HDR 的 PXD / HDR JPEG](./assets/diagram.svg)

4. 展开首个操作的“显示更多”，启用载入 HDR 内容。将其他 Pixelmator 编辑放在此次转换之后，每个操作接收上一步结果。

5. 再次使用 Pixelmator 将处理后的 PXD 转成 JPEG 或其他支持 HDR 的格式。把“存储文件”连接到第二次转换的结果，指定输出文件夹。

6. 先选少量文件运行。开启 HDR 载入后重开结果比较高光。若存下的是 PXD，检查“存储文件”引用的是哪次转换的变量。
