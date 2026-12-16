---
name: macos-preview-background-removal
title: "即时 Alpha 与自动移除背景"
description: "拖移控制颜色容差，或让“预览”自动分离主体。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["即时 Alpha", "移除背景", "PNG"]
sources:
  - title: "移除背景或提取图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw15636/mac"
  - title: "给图像添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1501/mac"
  - title: "键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/cpprvw0003/mac"
---

# 即时 Alpha 与自动移除背景

拖移控制颜色容差，或让“预览”自动分离主体。

1. `工具 > 移除背景`（`⇧⌘K`）一次分离识别到的主体。若细小边缘消失，按 `⌘Z` 撤销。

2. 背景颜色较一致时，按 `⇧⌘A` 打开标记工具栏，选取**即时 Alpha**。从有代表性的背景像素开始拖移。

3. 带颜色的覆盖层显示选中的相近颜色区域。拖远可扩大容差，向起点拖回可将主体排除在外。

![短拖 · 小范围  /  长拖 · 扩大范围  /  删除 · 透明](./assets/diagram.svg)

4. 松开后按 `Delete`。对不相连的空隙分别短距离拖移。若选中的是主体，先用`编辑 > 反向选择`再删除。

5. 提示转换为 PNG 时点按**转换**可保留透明度。要保留原 JPEG，点按**取消**，选取`文件 > 复制`后处理副本。

6. 若前景与背景颜色接近，选取`选择工具 > 智能套索`，沿边缘描绘，让轮廓位于粗边框内。
