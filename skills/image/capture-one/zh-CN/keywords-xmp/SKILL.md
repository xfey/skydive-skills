---
name: capture-one-keywords-xmp
title: "分层关键字与 XMP 同步方向"
description: "关键字库保存可复用的词条。分配给变体的关键字可通过 XMP 附属文件交换。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["关键字", "关键字库", "XMP", "元数据", "Keywords", "Keyword Library", "Metadata"]
sources:
  - title: "Hierarchical keywords"
    url: "https://support.captureone.com/hc/en-us/articles/360002544338-Hierarchical-keywords"
  - title: "Keyword library"
    url: "https://support.captureone.com/hc/en-us/articles/360002544378-Keyword-library"
  - title: "Metadata in XMP sidecar files"
    url: "https://support.captureone.com/hc/en-us/articles/360002544898-Metadata-in-XMP-sidecar-files"
---

# 分层关键字与 XMP 同步方向

关键字库保存可复用的词条。分配给变体的关键字可通过 XMP 附属文件交换。

1. 在**关键字**中依次输入父词、**>** 和子词，按 **Return**（Windows **Enter**）。先写子词时用 **<**。

2. 在**关键字库**拖动词条调整分支。在关键字工具点 **×** 移除已分配的父词时，其子词也会移除。

![层级 (父级 → 子级) · 载入 (XMP → 目录) · 完全同步 (XMP ↔ 目录)](./assets/controls.svg)

3. 在 **Capture One > 设置**（Windows **编辑 > 首选项**）找到**元数据 > 自动同步附属 XMP**。**载入**读取外部更改，**完全同步**还会写入附属文件。

4. 关闭自动同步后，用**图像 > 载入元数据**读取，或用**同步元数据**双向更新所选文件。XMP 不携带 Capture One 蒙版。
