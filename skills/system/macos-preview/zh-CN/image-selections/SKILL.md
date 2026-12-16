---
name: macos-preview-image-selections
title: "选择工具、智能套索与图像裁剪"
description: "沿复杂边缘描绘、反向选择，或按测量尺寸裁剪矩形。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["椭圆选择", "智能套索", "反向选择", "裁剪"]
sources:
  - title: "给图像添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1501/mac"
  - title: "移除背景或提取图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw15636/mac"
  - title: "裁剪、旋转图像或调整图像大小 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw2015/mac"
---

# 选择工具、智能套索与图像裁剪

沿复杂边缘描绘、反向选择，或按测量尺寸裁剪矩形。

1. 按 `⇧⌘A` 显示标记工具栏，打开**选择工具**。**矩形选择**确定裁剪框，**椭圆选择**圈出可拷贝或删除的椭圆区域。

2. 用**套索选择**徒手勾勒边界。用**智能套索**时将实际边缘保持在粗边框内，让“预览”沿明暗变化寻找轮廓。

3. 让首尾相接即可闭合。提前松开会用直线连接两端，可能切过主体。

![矩形 · 确定边界  /  椭圆 · 选中内部  /  套索 · 沿边描绘](./assets/diagram.svg)

4. 按 `⌘C` 再按 `⌘N` 可获得独立副本。要清除外围，选取`编辑 > 反向选择`后按 `Delete`。若需透明背景，按提示转换为 PNG。

5. 精确裁剪矩形时，移动选区或拖移四角，用 `⌘I` → **裁剪检查器**查看尺寸，再选取`工具 > 裁剪`（`⌘K`）。

6. 保存裁剪后的图像会丢弃外围像素。要保留完整画布，请在裁剪前选取`文件 > 复制`。
