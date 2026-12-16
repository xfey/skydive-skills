---
name: lightroom-classic-vectorscope
title: "矢量示波器的色相、饱和度与肤色指示"
description: "矢量示波器在指定预览色彩空间中以角度表示色相，以半径表示饱和度。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["矢量示波器", "肤色", "预览色彩空间", "直方图"]
sources:
  - title: "使用矢量示波器分析颜色和肤色"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/analyze-color-tones-using-vectorscope.html"
  - title: "What's new in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/whats-new.html"
---

# 矢量示波器的色相、饱和度与肤色指示

16.0 中按 **D** 进入**修改照片**，右键直方图选**显示矢量示波器**。右键图表可切回。

1. 在**预览色彩空间**选择 sRGB 或 Display P3 等目标空间。比较时保持空间一致，此菜单只改变分析显示。

2. 黑、灰、白聚在中心。外围六个点标明色相方向。向外延伸的色群表示饱和度高，不代表亮度高。

![中心为中性色 · 肤色指示线 · 向外饱和度增加](./assets/controls.svg)

3. 在**蒙版**（**Shift+W**）中悬停于照片查看取样点。将中性区域与中心比较，肤色样本与倾斜的**皮肤**指示带比较。

4. 调白平衡纠正整体偏色，或用点颜色把某一色群往中心收。肤色带适合中性光参考，有色照明下样本可以偏离。
