---
name: affinity-designer-pdfx-print
title: "PDF/X-4 色彩、出血、标记与字体"
description: "按印厂要求设置印刷 PDF 的印刷色、专色版和裁切余量。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["出血", "裁切标记", "专色版", "PDF/X-4", "嵌入字体"]
sources:
  - title: "Affinity Designer 2 · 导出"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ShareSavePrint/export.html"
  - title: "Affinity Designer 2 · 导出设置"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportSettings.html"
  - title: "Affinity Designer 2 · 设置出血"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ShareSavePrint/bleed.html"
  - title: "Affinity Designer 2 · 斑点颜色"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/spotClr.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# PDF/X-4 色彩、出血、标记与字体

按印厂要求设置印刷 PDF 的印刷色、专色版和裁切余量。

1. 在**文件 > 文档设置 > 出血**输入规定余量，把贴边图稿延伸至出血线。按 **⌥⇧⌘S**（**Ctrl+Alt+Shift+S**）打开**文件 > 导出**，选择 **PDF** 并指定**区域**，设**高级 > 兼容性 > PDF/X-4**。

2. CMYK 印件选择**色彩空间 > CMYK**及印厂提供的**配置文件**。**转换图像颜色空间**也会转换置入图像。启用**执行斑点颜色**保留专色版，按印厂要求设置**叠印黑色**。

![PDF/X-4 色彩、出血、标记与字体 · 出血 · 裁切标记 · 专色版](./assets/controls.svg)

3. 启用**包含出血**。若需标记，开启**包含打印机标记**，保留**裁切标记**，取消多余标记。标记指示裁切位置，出血区图像仍由原稿提供。

4. 在**嵌入字体**中，对允许嵌入的字体选择**所有字体**。要求转曲时选**文本作为曲线**。转曲仅作用于输出 PDF，文字无法再搜索或编辑，源文档保持不变。
