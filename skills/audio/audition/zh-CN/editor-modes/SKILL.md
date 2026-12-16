---
name: audition-editor-modes
title: "波形编辑与多轨会话的源文件引用"
description: "区分源文件编辑和剪辑编辑，追踪多个剪辑共用的媒体。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["波形", "多轨", "SESX"]
sources:
  - title: "使用 Audition 查看、缩放和导航音频 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/viewing-zooming-navigating-audio.html"
  - title: "在 Audition 中创建、打开或导入音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/creating-opening-files.html"
  - title: "了解如何编辑和排列剪辑 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/arranging-editing-multitrack-clips.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 波形编辑与多轨会话的源文件引用

剪辑只引用文件的一段。多个剪辑可能读取同一批采样。

1. 按 **1** 切换，或在`视图`中选择`波形编辑器`或`多轨编辑器`。双击多轨剪辑可在波形中打开源文件。

2. **波形**采用破坏性编辑，直接改写采样。编辑时可以撤消，保存到原文件后，所有引用都会读到改动。

![波形 · 源文件采样 · 多轨 · 剪辑位置 · .sesx · 混音 · 新音频文件](./assets/diagram.svg)

3. **多轨**将修剪边界、位置、效果和包络写入非破坏性的 `.sesx` 会话。这个 XML 文件需要配套的媒体。

4. 要独立改写某一份音频，用移动工具右键拖动剪辑并选**复制唯一当前位置**。按住 **Option**（Alt）拖动剪辑标头可创建共用波形的引用副本。

5. 右键拖过时间标尺放大区间。用 **⌘←/→**（Ctrl+左/右箭头）在剪辑边缘、选区端点和标记之间跳转。
