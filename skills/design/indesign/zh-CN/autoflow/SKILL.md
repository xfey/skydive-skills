---
name: indesign-autoflow
title: "手动排文、半自动排文与固定页面自动排文"
description: "用置入时的修饰键决定后续框架的创建方式以及能否增加页面。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["置入", "载入文本光标", "自动排文", "固定页面自动排文"]
sources:
  - title: "导入文本文件"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/add-and-import-text/import-text-files.html"
  - title: "串接文本框架"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/add-and-import-text/thread-text-frames.html"
  - title: "设置智能文本重排"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/add-and-import-text/set-up-smart-text-reflow.html"
---

# 手动排文、半自动排文与固定页面自动排文

排文修饰键在载入文本的光标落版时生效。后续编辑引起的增页由智能文本重排控制。

1. **手动**　取消框架选择，按 `⌘D`（`Ctrl+D`）执行 `文件 > 置入`，载入文本文件。在栏内单击按栏宽建框，或拖出指定矩形。单击红色加号载入剩余文字。

2. **半自动**　按住 `⌥`（`Alt`）单击。剩余文字自动回到光标中。继续逐框指定位置，每次落版时保持修饰键按下。

![自动排文 · Shift · 按需增页 · 固定页面自动排文 · Option / Alt + Shift · 止于末页](./assets/autoflow.svg)

3. **自动**　在起始栏按 `⇧+单击`（`Shift+单击`）。InDesign 创建并串接框架，按需增页直到排完。从已串接框架开始时先利用现有串接。

4. **固定页面自动排文**　按 `⌥⇧+单击`（`Alt+Shift+单击`）只填充已有页面。末框出现红色加号时，剩余文字仍属于该文章。
