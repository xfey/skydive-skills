---
name: macos-preview-redaction
title: "永久编校与 PDF 隐藏内容"
description: "移除敏感页面内容，并检查文稿其他位置是否仍有副本。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["编校", "编校选择", "目录"]
sources:
  - title: "给 PDF 添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw11580/mac"
  - title: "查找 PDF 中的文本 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw2014/mac"
  - title: "裁剪或旋转 PDF · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw11567/mac"
---

# 永久编校与 PDF 隐藏内容

移除敏感页面内容，并检查文稿其他位置是否仍有副本。

1. 先选取`文件 > 复制`。选取`工具 > 编校`或标记工具栏（`⇧⌘A`）中的**编校选择**，留意永久移除提示。

2. 拖过要移除的文字。处理矢量图形时，若支持区域编校，请用矩形框住整个图形。

3. 黑色形状只会盖住下方文字或矢量图形，裁剪只隐藏页边。这两种操作均无法可靠移除底层页面对象。

![矩形 · 覆盖  /  裁剪 · 隐藏  /  编校 · 移除](./assets/diagram.svg)

4. 在编辑中检查编校范围，用 `⌘Z` 纠正误选。保存（`⌘S`）并关闭副本，从已保存页面中移除所选内容。按 Apple 的说明，关闭文稿后编校即永久生效。

5. 重新打开输出文件，用 `⌘F` 搜索，尝试跨边界拷贝，并放大检查图形。仅靠搜索无法判断扫描图像是否已处理。

6. `显示 > 目录`仍可能列出指向已编校文字的条目。共享前还要分别检查重复页眉、评论及元数据。
