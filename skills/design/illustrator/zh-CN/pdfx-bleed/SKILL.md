---
name: illustrator-pdfx-bleed
title: "PDF/X-4 输出：成品框、出血、标记位移与输出意图"
description: "PDF/X-4 保留实时透明度，画板、出血和输出配置文件共同定义印刷边界与色彩条件。"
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
---

# PDF/X-4 输出：成品框、出血、标记位移与输出意图

画板决定成品尺寸，出血在成品线外延伸输出区域。内侧安全边距由版面另行确定。

1. **设置出血**　按 **Option+Cmd+P**（Windows **Alt+Ctrl+P**）打开 `文件 > 文档设置`。按印厂要求输入**出血**值，将满版图稿延伸到红色参考线。仅设数值不会补图。
2. **计算边界**　四边出血均为 b 时，出血框为 **(W + 2b) × (H + 2b)**。成品 90 × 54 mm、出血 3 mm 时为 96 × 60 mm。向内留 5 mm 后可用区域为 80 × 44 mm。

![成品始终为 90 × 54 mm · 文字向内留 5 mm · 出血 3 mm 后为 96 × 60 mm](./assets/setup.svg)

3. **选择预设**　选 `文件 > 存储副本` > **Adobe PDF**，指定画板，选择约定的 **PDF/X-4** 预设，保留实时透明度并使用色彩管理。
4. **定位标记**　在**标记和出血**勾选**使用文档出血设置**。按需添加**裁切标记**，将**位移**设为不小于出血值，以免标记进入出血区。
5. **设置输出意图**　在**输出**中将**PDF/X 输出意图配置文件名称**设为约定的印刷条件。另行检查颜色转换设置，保留需要的专色版。

![裁切标记应留在出血区外 · 偏移不足，标记进入出血区 · 偏移至少 3 mm](./assets/result.svg)
