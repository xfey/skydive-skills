---
name: wps-office-writer-typesetting
title: "Word Typesetting and paragraph cleanup"
description: "Separate surplus blank paragraphs, manual breaks and hard-wrapped lines."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Word Typesetting", "Paragraphs", "Line break", "Word wrap"]
sources:
  - title: "The Word Typesetting function in WPS Writer"
    url: "https://www.wps.com/academy/the-word-typesetting-function-in-wps-writer/1862940/"
  - title: "WPS Docs Find, Replace, and Locate Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742029543723010-wps-docs-find-replace-and-locate-feature-user-guide"
  - title: "巧用文字排版工具 快速排版-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/526.html"
  - title: "如何设置文档段落重排？"
    url: "https://help.wps.cn/c/docs-cjwt/2113567270157086721"
---

# Word Typesetting and paragraph cleanup

In Writer select the affected block. Open `Home > Word Typesetting`. Chinese ribbons expose paragraph reflow under `开始 > 排版 > 段落重排`.

1. Display formatting marks. A paragraph mark ends a paragraph, a bent arrow marks a manual line break inserted with `Shift+Return` (`Shift+Enter`), and automatic wrapping adds neither.

2. Choose `Delete > Delete Blank Paragraph` for empty paragraphs. Use **Delete Line Break** only where a manual break interrupts continuous text.

![Paragraphs · Line break · Word wrap](./assets/writer-typesetting.svg)

3. For precise control open `Home > Find and Replace > Replace`. Replace `^p^p` with `^p` once per pair. Repeating the pass collapses longer runs.

4. Reflow only hard-wrapped prose. Keep headings and list items outside the selection and preserve word spaces across joined English lines.
