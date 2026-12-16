---
name: illustrator-trace-cleanup
title: "把扫描墨稿描摹成干净的矢量标志"
description: "扩展前平衡阈值与杂色，扩展后只简化抖动轮廓，保住字腔和细小留白。"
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

# 把扫描墨稿描摹成干净的矢量标志

选印章中最窄的白缝和最细的墨线作参照，两处能同时保留时再扩展。

1. 选中扫描图，打开 `窗口 > 图像描摹`。设**模式 > 黑白**，开启**预览**。**阈值**先试 **128**，断墨时提高，白缝堵住时降低。
2. 在**高级**中，高分辨率扫描件的**杂色**先试 **20 px**，小图试 **3 px**。逐渐提高到去掉灰点，同时观察细小标点。

![阈值影响墨迹边界，阈值过高，白缝闭合，调低阈值，保留白缝](./assets/setup.svg)

3. 降低**路径**让毛边平顺。尖角变圆时再提高**角点**。将**忽略颜色**设为白色，去掉白底。
4. 轮廓满意后点**扩展**。按 **Shift+Cmd+G**（Windows **Shift+Ctrl+G**）取消编组，删除独立碎片，保留形成内孔的复合路径。
5. 只选毛糙的轮廓，执行 `对象 > 路径 > 简化`。对照简化前后的锚点数，白缝开始变形时回调。

![清理扩展后的路径，碎点和密集锚点，精简锚点，保留内孔](./assets/result.svg)
