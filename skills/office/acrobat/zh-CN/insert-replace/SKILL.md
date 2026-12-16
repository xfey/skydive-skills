---
name: acrobat-insert-replace
title: "插入页面与替换页面内容"
description: "在增加页面和保留原书签、链接的内容替换之间选择。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["组织页面", "插入页面", "替换页面"]
sources:
  - title: "将 PDF 插入其他 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/combine-files/insert-pdfs.html"
  - title: "替换 PDF 中的页面"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/organize-pages/replace-pages.html"
  - title: "在 PDF 中删除页面"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/organize-pages/delete-pages.html"
---

# 插入页面与替换页面内容

在增加页面和保留原书签、链接的内容替换之间选择。

1. 选`所有工具 > 组织页面 > 插入 > 从文件插入`，打开传入的 PDF。在**位置**指定首页、末页或指定页之前或之后。插入会改变后续页面的物理位置。

2. 修订已有页面时，在“组织页面”选**替换**，选择来源。在**替换页面**中为**原始文件**填目标范围，为**替换文件**填起始页。替换第 5–7 页并从 12 开始会用到第 12–14 页。

![原始文件 → 1 · 2 · 3 · 在第 2 页前插入 → 1 · A · 2 · 3 · 替换第 2 页 → 1 · A · 3](./assets/insert-replace.svg)

3. 替换更新文字与图像，原页的交互元素仍在。已有链接矩形保留原坐标，版面改变时需调整热区位置。

4. 删除缩略图会移除页面本身。再在相同序号插入的是新页面，无法靠页序恢复指向旧页的书签。
