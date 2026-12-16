---
name: acrobat-flattener-preview
title: "拼合器预览与光栅化范围"
description: "定位受透明度影响的对象，在矢量细节和光栅复杂度之间取舍。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["拼合器预览", "透明度", "光栅化"]
sources:
  - title: "透明度拼合 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/transparency-flattening-acrobat-pro.html"
  - title: "PDF 优化器设置"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
---

# 拼合器预览与光栅化范围

定位受透明度影响的对象，在矢量细节和光栅复杂度之间取舍。

1. 选`所有工具 > 使用印刷生产 > 拼合器预览`。在**高亮**先选**透明对象**，再选**所有受影响的对象**找出与透明效果相交的文字或路径。红色仅为预览标记。

2. 将**光栅／矢量平衡**调向 100 保留更多矢量。复杂交叠处仍可能光栅化。刷新预览，检查细线和文字附近的**光栅化复杂区域**。

![透明对象 → 阴影 · 受影响对象 → 文字和阴影 · 光栅化区域 → 相交部分](./assets/flattener-preview.svg)

3. Adobe 建议**线状图和文本分辨率**为 600–1200 ppi，**渐变和网格分辨率**为 150–300 ppi。**将所有文本转换为轮廓**会失去文字编辑能力，小字可能变粗。

4. PDF/X-1a 等需要拼合的流程在副本上应用。印厂接受 PDF/X-4 时可保留实时透明度。保存预设后可从**PDF 优化器 > 透明度**复用。
