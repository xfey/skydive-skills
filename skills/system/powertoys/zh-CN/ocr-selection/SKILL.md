---
name: powertoys-ocr-selection
title: "选择文本提取程序的 OCR 语言并移动选区"
description: "按画面文字选择识别语言，移动选框时保持原尺寸。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["文本提取程序", "OCR 语言包", "Shift 选区"]
sources:
  - title: "文本提取程序 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/text-extractor"
---

# 选择文本提取程序的 OCR 语言并移动选区

按画面文字选择识别语言，移动选框时保持原尺寸。

1. 进入 **PowerToys 设置 > 文本提取程序 > 首选语言**，选择画面中的语言。只有已安装 Windows OCR 组件的语言可用。

2. 若缺少语言，在 **Windows 设置 > 时间和语言 > 语言和区域 > 添加语言** 安装对应语言功能，并确认已安装 OCR 组件。仅添加键盘布局无法启用识别。

3. 按 **Win+Shift+T**。按住鼠标主键紧贴目标文字拖动，避开相邻栏。

![语言 — 已安装的 OCR → 选取 — Win + Shift + T → 移动选框 — 按住 Shift](./assets/diagram.svg)

4. 拖动时按住 **Shift** 平移整个选框。先松开 **Shift** 可继续调整尺寸，按 **Esc** 取消。

5. 松开鼠标即可识别并复制，按 **Ctrl+V** 粘贴。标点或相近字符粘连时，可放大原内容并缩小捕获范围。
