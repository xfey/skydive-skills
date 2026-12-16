---
name: photoshop-camera-raw-mask-intersections
title: "Camera Raw 蒙版的添加、减去与相交"
description: "组合空间蒙版与范围蒙版，控制明亮度过渡并检查部分覆盖区域。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [Camera Raw, 蒙版, 相交, 明亮度范围, 天空]
sources:
  - title: "Apply Masking for local adjustments in Camera Raw | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/edit-and-enhance-images/masking-and-local-adjustments/masking.html"
  - title: "How to use Range Masks in Lightroom and Camera RAW - Luminosity Masks - PhotoshopCAFE"
    url: "https://photoshopcafe.com/use-range-masks-lightroom-camera-raw-luminosity-masks/"
---

# Camera Raw 蒙版的添加、减去与相交

同一蒙版内的各个组件共用调整滑块。需要分别调节参数时，另建蒙版。

1. 选 `图层 > 智能对象 > 转换为智能对象`，按 **Shift+Cmd+A**（Windows **Shift+Ctrl+A**）打开 `滤镜 > Camera Raw 滤镜`。
2. 打开 **蒙版**，用 **选择主体**、**选择天空** 或渐变建立基础范围。按 **O** 切换叠加。**添加** 扩大范围，**减去** 排除区域。
3. 点蒙版旁的 **…**，选 **与蒙版相交 > 明亮度范围**，只保留重叠区域。在图像上拖动取样，也可直接设定两端，如 **65–100** 选亮部。

![天空与亮部的交集，天空，全图亮部，相交结果](./assets/diagram.svg)

4. 拉开内外手柄让边界逐渐过渡。按颜色限定时改选 **颜色范围**，按住 **Shift** 单击补充颜色样本。
5. 用 **减去 > 画笔** 局部修正。降低 **流量** 可逐笔减弱覆盖。按 **O** 隐藏叠加，再调 **曝光** 或 **高光**。

![蒙版组成，选择天空，明亮度范围，画笔](./assets/settings.svg)
