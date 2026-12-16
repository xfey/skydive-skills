---
name: word-pdf-bookmarks
title: "导出带标题书签与结构标记的 PDF"
description: "选择 PDF 转换方式，导出标题大纲并控制是否包含修订标记。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["PDF", "创建书签时使用", "标题", "文档结构标记"]
sources:
  - title: "在 Office 桌面应用中保存或转换为 PDF 或 XPS | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps"
  - title: "WebAIM: PDF Accessibility - Converting Documents to PDF"
    url: "https://webaim.org/techniques/acrobat/converting"
---

# 导出带标题书签与结构标记的 PDF

PDF **书签**显示在阅读器导航面板中，**结构标记**向辅助软件提供阅读顺序和内容角色。

1. 用 `⌘⌥1/2/3`（`Ctrl+Alt+1/2/3`）套用标题 1 至 3。在`视图 > 导航窗格`查看层级，按 `⌘A`（`Ctrl+A`）再按 `F9` 更新正文域。

2. Mac `文件 > 另存为 > PDF` 的**最适合电子分发和辅助功能**使用 Microsoft 联机服务。**最适合打印**可能丢失链接。Mac 没有 Windows 的书签来源选择器。

![PDF 选项与输出位置](./assets/pdf-bookmarks.svg)

3. Windows 用`文件 > 导出 > 创建 PDF/XPS > 选项`。勾选**创建书签时使用**，选**标题**生成大纲，或选 **Word 书签**使用命名目标。保留**辅助功能文档结构标记**。

4. 在**发布内容**中选**文档**或**显示标记的文档**。在 PDF 阅读器的书签面板查看大纲条目，目录页里的文字链接与面板书签是两套机制。
