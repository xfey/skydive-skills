---
name: obsidian-pdf-navigation
title: "PDF 跨页显示、选区链接与区域语法"
description: "设置奇偶页配对，复制带出处的引文，辨别内置页面嵌入与可选的矩形裁剪语法。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["PDF", "显示选项", "复制为引用", "复制到选区的链接"]
sources:
  - title: "Obsidian 帮助 · PDF"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/PDF.md"
  - title: "Obsidian 帮助 · 插入文件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E6%8F%92%E5%85%A5%E6%96%87%E4%BB%B6.md"
  - title: "PDF++ · Embedding rectangular selections"
    url: "https://ryotaushio.github.io/obsidian-pdf-plus/embedding-rectangular-selections.html"
---

# PDF 跨页显示、选区链接与区域语法

桌面版 PDF 阅读器可链接到页码、章节或所选文字，目标位置仍在原 PDF 内。

1. 打开 PDF，在**侧边栏选项**中选**缩略图**或**目录**。右键单击缩略图复制页面链接。粘贴后在链接前加 `!` 即可嵌入该页。

2. 在**显示选项**选择**适应宽度**或**适应高度**。**双页（奇数）**将第 1、2 页并列。**双页（偶数）**单独显示第 1 页，再将第 2、3 页并列。

![跨页模式下的左右页码](./assets/pdf-navigation.svg)

3. 按 `⌘F`（`Ctrl+F`）查找，在搜索设置选择**全字匹配**或**匹配变音符号**。选中文字，右键选**复制为引用**得到带链接的引文，或选**复制到选区的链接**只复制链接。

4. 内置页面嵌入写作 `![[file.pdf#page=2]]`。可选第三方插件 **PDF++** 支持 `![[file.pdf#page=2&rect=40,60,260,190]]`，四个数依次是左下角和右上角的 PDF 坐标。未安装时可使用页面或文字选区链接。
