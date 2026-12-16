---
name: affinity-designer-slice-paths
title: "路径令牌与连续导出切片"
description: "自动生成不同文件名，在多个切片之间复用连续导出设置。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["文档名称", "切片名称", "比例后缀", "连续", "路径"]
sources:
  - title: "Affinity Designer 2 · 切片面板（仅导出角色）"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/slicesPanel.html"
  - title: "Affinity Designer 2 · 使用切片"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportSlices.html"
  - title: "Affinity Designer 2 · 使用导出角色导出"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportPersona.html"
---

# 路径令牌与连续导出切片

自动生成不同文件名，在多个切片之间复用连续导出设置。

1. 打开**导出角色 > 切片**并展开格式下的尺寸行。打开其他属性编辑**路径**。可组合固定文字、用斜杠分隔的文件夹、预定义令牌及自定义变量。

2. 用**文档名称**生成不含文档扩展名的文件夹。依次加上 **/**、**切片名称**和**比例后缀**。名为 Mark 的 PNG 可生成 `Mark.png` 和 `Mark@2x.png`，1x 后缀为空。

![路径令牌与连续导出切片 · 文档名称 · 切片名称 · 比例后缀](./assets/controls.svg)

3. 多种绝对尺寸可添加**宽度**或**高度**区分输出。在源切片选**将导出设置复制到剪贴板**，在目标切片选**从剪贴板替换导出设置**。

4. 勾选目标切片，单击**导出切片 (n)** 并选定文件夹，此时**连续**可用。启用后，切片内容变化会自动重写对应文件。
