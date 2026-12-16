---
name: powerpoint-pdf-export
title: "PDF 页面范围、备注与辅助功能标签"
description: "指定静态页面内容，发布 PDF 时保留文档结构。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [PDF, 导出, 选项, 备注页, 辅助功能标签]
sources:
  - title: "Create accessible PDFs | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/office-accessibility/create-accessible-pdfs"
  - title: "将 PowerPoint 演示文稿另存为 PDF 文件 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/training/save-powerpoint-presentations-as-pdf-files"
  - title: "打印带或不带演讲者备注的幻灯片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/print-slides-with-or-without-speaker-notes"
---

# PDF 页面范围、备注与辅助功能标签

Mac 用`文件 > 导出 > PDF`。要指定部分页面或备注版式，可在`文件 > 打印 > 显示详细信息`设置页码范围和布局，再选`PDF > 存储为 PDF`。

1. Windows 选择`文件 > 导出 > 创建 PDF/XPS > 选项`。选**全部**、**当前幻灯片**、**所选内容**或页码范围。在**发布内容**中选**幻灯片**、**讲义**或**备注页**。

2. Windows 的**包括隐藏幻灯片**决定是否输出隐藏页。**标准**偏重打印质量，**最小文件大小**降低图片细节以缩小文件。

![幻灯片 (整页)，备注页 (幻灯片与备注)，讲义 (2 × 3)](./assets/pdf-export.svg)

3. 要导出带标签的 PDF，Mac 若提供则选**最适合电子分发和辅助功能**，Windows 勾选**辅助功能文档结构标记**。Mac 的电子分发选项通过 Microsoft 在线服务保留对象超链接。打印成 PDF 可能丢失标签和链接。

4. 动画会合为静态页面，放映中交替出现的对象可能重叠。需要分步页面时，可用多个幻灯片副本分别保留各状态。
