---
name: illustrator-pdfx-bleed
title: "按成品尺寸和出血导出 PDF/X-4 名片"
description: "区分成品线与出血线，设置裁切标记偏移并指定印厂认可的 PDF/X 输出意图。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [PDF/X-4, 出血, 裁切标记, 输出意图, 印前]
sources:
  - title: "保存并导出 Adobe PDF 文件"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/save-and-export/export-files-to-different-formats/save-and-export-adobe-pdf-files.html"
  - title: "Adobe PDF 预设"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/save-and-export/export-files-to-different-formats/adobe-pdf-presets.html"
  - title: "PDF 标记、出血和颜色输出选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/save-and-export/export-files-to-different-formats/pdf-marks-bleeds-and-color-output-options.html"
  - title: "How To Prepare a Business Card Design for Print"
    url: "https://blog.spoongraphics.co.uk/tutorials/how-to-prepare-a-business-card-design-for-print"
---

# 按成品尺寸和出血导出 PDF/X-4 名片

以 **90 × 54 mm** 名片、四边各 **3 mm** 出血为例，背景覆盖 **96 × 60 mm**，画板保持成品尺寸。

1. 按 **Option+Cmd+P**（Windows **Alt+Ctrl+P**）打开 `文件 > 文档设置`。联动四个**出血**值，填 **3 mm** 或印厂指定值。
2. 将所有满版背景延伸到红色出血线。文字放在裁切线以内，例如各内缩 **5 mm**。只设置出血数值不会自动补图。

![成品始终为 90 × 54 mm，文字向内留 5 mm，出血 3 mm 后为 96 × 60 mm](./assets/setup.svg)

3. 选 `文件 > 存储副本`，格式选 **Adobe PDF**，指定画板。印厂接受实时透明度时，选 **PDF/X-4** 预设。
4. 在**标记和出血**勾选**使用文档出血设置**。按要求添加**裁切标记**，**位移**至少等于出血值，避免标记落进出血区。
5. 在**输出**中使**PDF/X 输出意图配置文件名称**与约定印刷条件一致。需保留的专色不要转成印刷色。存储 PDF 后对照成品框与出血框尺寸。

![裁切标记应留在出血区外，偏移不足，标记进入出血区，偏移至少 3 mm](./assets/result.svg)
