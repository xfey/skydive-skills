---
name: indesign-bleed-slug
title: "成品尺寸、边距、出血与辅助信息区"
description: "设定页面内外的生产边界，将文档出血值传给印刷 PDF。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["文档设置", "边距和分栏", "出血", "辅助信息区"]
sources:
  - title: "更改文档设置、边距和分栏"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/create-documents/change-document-setup.html"
  - title: "打印出血和概要区域"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/page-set-up-and-printer-marks/print-bleed-and-slug-areas.html"
  - title: "InDesign 中的 Adobe PDF 导出选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/save-and-export/adobe-pdf-export-options.html"
---

# 成品尺寸、边距、出血与辅助信息区

页面宽高即裁切后的成品尺寸。边距位于页内，出血和辅助信息区的距离都从裁切边缘量起。

1. **几何范围**　选 `文件 > 文档设置`，展开**出血和辅助信息区**。链接四个数值可等距设置，对页需要不同的内外侧距离时解除链接。

2. **出血**　框架和可见图像都要延伸到红线。210 × 297 mm 页面四边各出血 3 mm 时覆盖 216 × 303 mm。实际出血量按印厂要求设置。

![成品与边距 · 白色裁切边 · 页内边距参考线 · 出血与辅助信息区 · 红色出血线 · 蓝色说明区边界](./assets/bleed-slug.svg)

3. **页内**　选中页面或主页后执行 `版面 > 边距和分栏`。边距参考线用于定位正文，不会裁切对象。生产说明放在出血线外、辅助信息区以内。

4. **输出**　在 `Adobe PDF（打印）> 标记和出血` 勾选**使用文档出血设置**。需要说明时另勾选**包含辅助信息区**。标记位移至少等于出血量，以免标记进入出血范围。
