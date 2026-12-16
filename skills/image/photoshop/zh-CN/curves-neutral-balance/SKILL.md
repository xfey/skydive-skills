---
name: photoshop-curves-neutral-balance
title: "曲线灰场、RGB 取样与分通道校色"
description: "在两档亮度的中性区域读数，用分通道曲线修掉暗部残余色偏，稳定亮部。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [曲线, 白平衡, 灰场, 信息, 偏色]
sources:
  - title: "在 Photoshop 中使用“色阶”和“曲线”滴管工具调整颜色和色调 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/color-corrections/adjust-color-tone-levels-curves-eyedroppers.html"
  - title: "在 Photoshop 中查看像素颜色值 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/selective-color-adjustments/view-pixel-color-values-in-an-image.html"
  - title: "偏蓝色，五个校正偏色照片的方法 - 校正偏色 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2016/143340.html"
---

# 曲线灰场、RGB 取样与分通道校色

选灰卡或已知中性的物体。通道已溢出的白色反光无法反映真实光色。

1. 打开 `窗口 > 信息`。选 **颜色取样器工具**，设 **5 × 5 平均**，标记中灰和较暗的中性区域各一处。
2. 选 `图层 > 新建调整图层 > 曲线`。在 **属性** 选中间的灰场滴管，点中灰区域。
3. 在 **信息** 查看校正后的 RGB 读数。新建第二层 **曲线**，使这些读数成为输入值。切到仍有偏色的通道，在已平衡的中间调处加点，输入输出相等。

![蓝通道，暗部 52 · 53 · 67，蓝 67 → 53，中性 52 · 53 · 53](./assets/diagram.svg)

4. 例如暗部读数 **52 / 53 / 67** 表示蓝色偏高。切到 **蓝**，设 **输入 67**，**输出** 降到 **53** 附近，同时观察中灰取样点。**颜色** 模式可保留明度。
5. 混合光源下，按 **Cmd+G**（Windows **Ctrl+G**）将两层曲线编组，用组蒙版限定到与中性样本受同一光源照射的区域。

![取样读数，中灰，暗部偏蓝，混合光](./assets/settings.svg)
