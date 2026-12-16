---
name: raycast-paste-formats
title: "粘贴前编辑内容与识别图片文字"
description: "从原始格式中选择粘贴方式，临时去除样式，或从截屏提取文字。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Paste as…", "Edit Content", "OCR", "Paste as Plain Text", "剪贴与片段"]
sources:
  - title: "Clipboard History · Raycast Manual"
    url: "https://manual.raycast.com/clipboard-history"
---

# 粘贴前编辑内容与识别图片文字

从原始格式中选择粘贴方式，临时去除样式，或从截屏提取文字。

1. 运行 **Clipboard History**，选择文本、链接或颜色记录，用 `⌘K → Edit Content` 在粘贴前修改内容。

2. 选 **Paste as Plain Text** 仅本次去除样式。**Paste as…** 可从来源提供的 HTML、RTF 等格式中选择。

3. 要默认去除格式，在 **Settings → Clipboard History** 打开 **Prefer pasting as plain text**。

![Styled text → 粘贴为纯文本 · Screenshot → 识别并复制图中文字 · QR code → 复制二维码中的网址](./assets/diagram.svg)

4. 在同一页开启 **Text Recognition** 后，可按图中文字搜索复制过的图片。用 `⌘P → Images` 将范围限定到图片。

5. 在截屏条目上用 `⌘K → Copy Text from Image` 提取文字，回到编辑器按 `⌘V` 粘贴。

6. 要提取二维码中的网址，选 **Copy Text from QR Code**。如果原图只有 TIFF 格式而目标需要 PNG，选 **Paste as PNG**。
