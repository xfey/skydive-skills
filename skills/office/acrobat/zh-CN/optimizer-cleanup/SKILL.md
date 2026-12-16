---
name: acrobat-optimizer-cleanup
title: "字体取消嵌入、丢弃数据与清理"
description: "缩减结构开销，同时保留必要的字体、标签与外部链接目标。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["PDF 优化器", "字体取消嵌入", "放弃对象", "清理"]
sources:
  - title: "使用高级选项减小 PDF 文件大小"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/advance-size-reduction.html"
  - title: "通过取消嵌入字体来减小 PDF 文件大小"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/compress-without-fonts.html"
  - title: "PDF 优化器设置"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
---

# 字体取消嵌入、丢弃数据与清理

缩减结构开销，同时保留必要的字体、标签与外部链接目标。

1. 选`文件 > 另存为其他 > 优化的 PDF`（Windows 从**菜单**进入）。在**字体**勾**不取消嵌入任何字体**保留嵌入副本。取消勾选后可将选中字体移至取消嵌入列表。阅读端缺字库时可能发生替换。

2. 保留 PDF/A 和 PDF/X 必需的字体。在**放弃对象**区分嵌入缩略图、搜索索引与文档标签、书签、表单动作。放弃标签会破坏逻辑结构。

![字体 → 可能被替换 · 放弃对象 → 标签与表单 · 清理 → 检查外部引用](./assets/optimizer-cleanup.svg)

3. **放弃用户数据**可删除元数据、附件、注释乃至整个表单域。**放弃对象**中的**拼合表单域**会将可见值并入页面。直接删除字段可能使值消失。

4. **清理**（部分版本为**整理**）中的**放弃未引用的已命名目标**只检查内部链接。保留网站或其他 PDF 调用的目标。快速 Web 查看会重组页面数据供逐步加载。另存处理结果。
