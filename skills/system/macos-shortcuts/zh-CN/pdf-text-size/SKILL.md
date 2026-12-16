---
name: macos-shortcuts-pdf-text-size
title: "提取 PDF 文本与压缩图像"
description: "分别处理文稿的文本层与内嵌图像大小。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["从 PDF 获取文本", "从图像中提取文本", "优化 PDF 文件大小"]
sources:
  - title: "“快捷指令”的新功能 · Apple 支持"
    url: "https://support.apple.com/zh-cn/101583"
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
---

# 提取 PDF 文本与压缩图像

分别处理文稿的文本层与内嵌图像大小。

1. 添加**从 PDF 获取文本**并指定 PDF 文件本身。使用纯文本结果搜索或执行**匹配文本**。

2. 要分别获得各页结果，先**将 PDF 拆分为页面**，再把提取操作放入**重复每一项**，PDF 参数选**重复项目**。

3. 纯图像扫描件可能没有文本。将页面渲染成图像后，使用**从图像中提取文本**进行识别。

![从 PDF 获取文本 — 文本层 · 从图像中提取文本 — 扫描页 · 优化 PDF 文件大小 — 内嵌图像](./assets/diagram.svg)

4. 若要缩小文稿，将**优化 PDF 文件大小**指向原始 PDF 记号。该操作压缩内嵌图像，以文本为主的文稿可能变化很小。

5. 分别读取原始文件和优化结果的**文件大小**。另存优化结果可保留原图的完整分辨率。
