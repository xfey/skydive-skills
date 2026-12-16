---
name: powerpoint-high-resolution-images
title: "高分辨率 PNG 导出与像素尺寸"
description: "计算幻灯片导出尺寸，在 Mac 和 Windows 控制输出像素数。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [PNG, DPI, ExportBitmapResolution, 幻灯片大小]
sources:
  - title: "How to export high-resolution (high-dpi) slides from PowerPoint | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/troubleshoot/microsoft-365-apps/powerpoint/change-export-slide-resolution"
  - title: "Save a slide as an image or as a separate presentation file | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/save-a-slide-as-an-image-or-as-a-separate-presentation-file"
  - title: "更改 PowerPoint 幻灯片的大小 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/change-the-size-of-your-powerpoint-slides"
---

# 高分辨率 PNG 导出与像素尺寸

像素宽度 = 英寸宽度 × 目标 DPI。13⅓ × 7.5 英寸的宽屏幻灯片在 96 dpi 下为 1280 × 720，在 300 dpi 下为 4000 × 2250。

1. Mac 选择`文件 > 导出 > 文件格式 > PNG`。选择**仅保存当前幻灯片**或所有页面，按幻灯片比例输入像素**宽度**和**高度**。

2. Windows 在`文件 > 另存为`选择 **PNG 可移植网络图形格式**，再选**仅此一张**或**所有幻灯片**。位图默认按 96 dpi 导出。

![宽屏 (13⅓ × 7.5 英寸)，96 dpi (1280 × 720)，300 dpi (4000 × 2250)](./assets/high-resolution-images.svg)

3. 要修改 Windows 当前用户默认值，先退出 PowerPoint。在注册表编辑器备份 `HKEY_CURRENT_USER\Software\Microsoft\Office\16.0\PowerPoint\Options`。在此新建或编辑 DWORD（32 位）`ExportBitmapResolution`，选**十进制**并输入 300。

4. 重新打开后导出。还原原值或删除新建值即可恢复默认行为。Windows Microsoft 365 单页上限为一亿像素。放大低分辨率位图不会增加细节。
