---
name: indesign-links-relink
title: "链接状态、文件夹重链接与嵌入图形"
description: "处理已修改或缺失的源文件，批量更换路径并查看置入实例。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["链接", "更新链接", "重新链接到文件夹", "有效 PPI"]
sources:
  - title: "“链接”面板概述"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-links/links-panel-overview.html"
  - title: "更新、恢复和替换链接"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-links/update-restore-replace-links.html"
  - title: "在文档中嵌入或取消嵌入图像"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-links/embed-unembed-images.html"
  - title: "图形显得像素化、模糊或颗粒感明显"
    url: "https://helpx.adobe.com/cn/indesign/desktop/troubleshoot/file-and-output-issues/pixelated-graphics.html"
---

# 链接状态、文件夹重链接与嵌入图形

链接记录外部文件及其置入实例。同一原图的多个实例可有不同的缩放和裁切。

1. **查看**　打开 `窗口 > 链接`。展开重复文件名并选中实例。链接信息显示路径和有效 PPI。转到链接可选中页面上的置入对象。

2. **刷新**　原路径文件已修改时用更新链接。缺失时用重新链接定位文件。启用在此文件夹中搜索缺失的链接，可一并查找同目录的其他原图。

![更新链接 · 原路径读取新内容 · 重新链接到文件夹 · 按文件名匹配新路径](./assets/links-relink.svg)

3. **改路径**　选中多项，从面板菜单选重新链接到文件夹。匹配目标目录中的同名文件，或指定统一的新扩展名。单项重新链接时勾选显示导入选项可变更 PDF 页码或裁切。

4. **嵌入**　嵌入链接将副本保存在 INDD 内，停止外部更新。取消嵌入链接可重新关联原文件或提取为新的链接文件。
