---
name: indesign-frame-fitting
title: "等比适合、裁切与自动适合"
description: "分别缩放图像、框架或两者，控制置入图形的可见范围。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["框架适合选项", "内容识别适合", "自动适合", "按比例填充框架"]
sources:
  - title: "使对象适合其框架"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/fit-object-to-frame.html"
  - title: "键盘快捷键"
    url: "https://helpx.adobe.com/cn/indesign/using/default-keyboard-shortcuts.html"
  - title: "移动框架或其内容"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/move-frame-content.html"
---

# 等比适合、裁切与自动适合

图形框架相当于独立内容上的裁切窗口，两者的宽高比可以不同。

1. **适合**　选框架，打开 `对象 > 适合`。**按比例适合内容**取框宽÷图宽、框高÷图高中的较小值。图像完整，框内可能留空。

2. **填充**　**按比例填充框架**取较大比值，多余部分被裁切。内容识别适合会围绕显著主体选择裁切范围。使框架适合内容会改变框架，内容适合框架可能拉伸图像。

![按比例适合内容 · 图像完整 · 上下留空 · 按比例填充框架 · 铺满框架 · 左右裁切](./assets/frame-fitting.svg)

3. **缩放**　关闭自动适合后，用选择工具拖动框架手柄改变裁切范围，拖动内容抓取器可在框内平移图像。按住 `⌘⇧`（`Ctrl+Shift`）拖动框架角点可同时等比缩放两者。

4. **自动**　在 `对象 > 适合 > 框架适合选项` 选择适合方式和对齐基准点。开启自动适合后，框架变更尺寸时会重新适合内容。
