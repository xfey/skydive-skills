---
name: pages-epub-export
title: "EPUB 布局、封面与导览元数据"
description: "选择可重排或固定页面，设置阅读方式、字体与图书元数据。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["EPUB", "可重排", "固定布局", "封面", "嵌入字体"]
sources:
  - title: "在 Mac 上的 Pages 文稿中转换为 Word、PDF 或其他文件格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tance1161f26/15.2/mac/1.0"
  - title: "在 Mac 上的 Pages 文稿中创建目录 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan5b8c588d6/16.0/mac/1.0"
  - title: "在 Mac 上的 Pages 文稿中将图书发布到 Apple Books · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan229f2ef0c/16.0/mac/1.0"
---

# EPUB 布局、封面与导览元数据

选择可重排或固定页面，设置阅读方式、字体与图书元数据。

1. 选取`文件 > 导出为 > EPUB`。填写出版用的标题与作者。“封面”可使用第一页、另选 PDF 或图像文件，或不使用封面。

2. 文字处理文稿的“可重排”允许读者更改字号并自动换行。“固定布局”保留对象位置与分栏。页面布局文稿只能使用固定布局。

3. 在“高级选项”中设定“类别”和“语言”。固定布局可在“显示为”中选“单页”或“双页”，后者用于跨页显示。

![可重排（适应屏幕），固定布局（保留位置），导览（按标题样式生成）](./assets/diagram.svg)

4. 在`显示 > 目录 > 编辑`中勾选标题样式并设置层级。启用“使用目录”以生成导览。重排后手动输入的页码可能失效。

5. 启用“嵌入字体”可包含 TrueType 和 OpenType 字体。点按“保存”，选择位置并点按“导出”。在“图书”中打开生成的 `.epub` 可查看导览与版面。
