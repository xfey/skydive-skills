---
name: premiere-pro-log-rec709-color-management
title: "色彩管理：源色彩空间覆盖、色调映射与 Rec.709 输出"
description: "指定 Log 与 SDR 素材的源色彩空间，区分输入转换和序列输出映射。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Log", "Rec.709", "色彩管理", "输入 LUT", "色调映射"]
sources:
  - title: "在 Premiere 中配置剪辑以进行色彩管理 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/set-up-color-management/color-management-using-clip-modify.html"
  - title: "在 Premiere 中配置序列色彩管理 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/set-up-color-management/configuring-sequence-color-management.html"
  - title: "Premiere 中的色彩管理和 Lumetri 颜色 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/set-up-color-management/lumetri-enhancements.html"
  - title: "了解 Premiere 中的 Lumetri 示波器 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
---

# 色彩管理：源色彩空间覆盖、色调映射与 Rec.709 输出

源元数据决定像素值如何转换到工作空间。序列输出色彩空间决定监看与导出的参考空间。

1. 选 Log 剪辑，打开**窗口 > Lumetri 颜色**，在**设置 > 源剪辑**查看**媒体色彩空间**，同时核对拍摄记录里的色域和伽马。

2. 非 RAW 素材识别错误时，用**覆盖媒体色彩空间**指定实拍组合，例如 S-Gamut3.Cine/S-Log3。已正确识别的 Rec.709 保持原样。

![只做一次色彩转换](./assets/transform.svg)

3. 在**序列 > 序列设置 > 颜色**选**宽色域（色调映射）**，将**输出色彩空间**设为 **Rec.709**。受管理的剪辑关闭**保留 RGB**。

4. 自动转换时**输入 LUT**留空。重复套用 Log 转 Rec.709 技术 LUT 可能压暗阴影、截断高光。**保留 RGB**可跳过所选源的输入转换。

5. 在**窗口 > Lumetri 示波器**看亮度波形。高光平顶可能表示截断，先核对源解释和色调映射，再调**基本校正 > 高光**。

![Log 转换前后的反差](./assets/before-after.png)
