---
name: photoshop-print-soft-proof
title: "CMYK 软打样、色域警告与配置文件转换"
description: "用印厂配置文件预览，局部修正溢色，再以相同转换方式制作交付副本。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [软打样, 色域警告, CMYK, ICC 配置文件]
sources:
  - title: "在桌面版 Photoshop 中识别和校正超出色域的颜色 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-modes/identify-and-correct-out-of-gamut-colors.html"
  - title: "在桌面版 Photoshop 中更改颜色配置文件 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-profiles/change-a-documents-color-profile.html"
  - title: "Basic Color Management in Photoshop for beginners - PhotoshopCAFE"
    url: "https://photoshopcafe.com/basic-color-management-in-photoshop-for-beginners/"
---

# CMYK 软打样、色域警告与配置文件转换

使用印厂提供的纸张与印刷机 ICC 配置文件。保留嵌入配置文件的 RGB 母版供其他输出使用。

1. 选 `视图 > 校样设置 > 自定`，**要模拟的设备** 选印厂 ICC。模拟转换时关闭保留颜色数值的选项。
2. 对比 **相对比色** 配 **黑场补偿** 与 **可感知** 的效果。配置文件支持时切换 **模拟纸张颜色** 观察纸白。
3. 按 **Cmd+Y**（Windows **Ctrl+Y**）切换 **校样颜色**。按 **Shift+Cmd+Y**（Windows **Shift+Ctrl+Y**）显示 **色域警告**，记下警告区中细节合并的位置，再关掉叠加。

![色域预览，RGB 颜色，警告区域，印刷模拟](./assets/diagram.svg)

4. 用带蒙版的 **色相/饱和度** 调整层把对应色段饱和度降低 **5–15**，重看校样。把印刷专用调整编组。
5. 交付 CMYK 时拼合副本，选 `编辑 > 转换为配置文件`，沿用同一 ICC 和转换方式。存 TIFF 时嵌入配置文件。**指定配置文件** 会重新解释原数值。

![配置文件处理，校样颜色，色域警告，转换为配置文件](./assets/settings.svg)
