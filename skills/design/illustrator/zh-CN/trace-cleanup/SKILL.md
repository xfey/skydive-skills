---
name: illustrator-trace-cleanup
title: "图像描摹：阈值、杂色、扩展与路径简化"
description: "图像描摹在扩展前控制像素分类和路径细节，扩展后可用简化命令减少指定轮廓的锚点。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [图像描摹, 阈值, 杂色, 扩展, 简化]
sources:
  - title: "将图像转换为矢量图形"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/trace-images-to-convert-raster-into-vector-artwork.html"
  - title: "“图像描摹”面板选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/image-trace-panel-options.html"
  - title: "编辑图像描摹结果"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-image-trace-results.html"
  - title: "手动简化路径"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/draw-shapes-and-paths/modify-paths/manually-simplify-paths.html"
---

# 图像描摹：阈值、杂色、扩展与路径简化

实时描摹保留位图来源和描摹参数。需要单独编辑路径时再扩展。

1. **划分像素**　选中位图，打开 `窗口 > 图像描摹`，选**模式 > 黑白**并开启**预览**。**阈值**可从 128 开始。提高数值会扩大黑色区域，降低数值可恢复窄白缝。
2. **过滤杂色**　在**高级**中用**杂色**设置忽略区域的大小。低分辨率图像可试 **1–10 px**，高分辨率可试 **20–50 px**。数值越大，忽略的小细节越多。

![黑白描摹的阈值 · 阈值过高，白缝闭合 · 调低阈值，保留白缝](./assets/setup.svg)

3. **拟合边缘**　提高**路径**可贴紧原图，降低可平滑毛边。提高**角点**可保留尖锐转折。将**忽略颜色**设为白色可去掉白色形状。
4. **扩展**　点**扩展**固定描摹结果。按 **Shift+Cmd+G**（Windows **Shift+Ctrl+G**）取消编组，删除杂散形状。保留形成内孔的复合路径。
5. **局部简化**　选中毛糙轮廓，执行 `对象 > 路径 > 简化`。比较前后锚点数。若转角偏移或开口闭合，降低简化程度。

![清理扩展后的路径 · 碎点和密集锚点 · 精简锚点，保留内孔](./assets/result.svg)
