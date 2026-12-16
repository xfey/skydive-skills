---
name: photoshop-selective-color-skin
title: "可选颜色的颜色范围与相对、绝对调整"
description: "针对指定颜色组增减青、洋红、黄、黑分量，并用图层蒙版限制作用区域。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [可选颜色, 肤色, 红色, 黄色, 相对]
sources:
  - title: "在桌面版 Photoshop 中进行选择性颜色调整 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/selective-color-adjustments/make-selective-color-adjustments.html"
  - title: "在 Photoshop 中添加和编辑图层蒙版 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
---

# 可选颜色的颜色范围与相对、绝对调整

RGB 文档也能使用可选颜色的 CMYK 滑块。**颜色** 下拉菜单决定哪些像素参与调整。

1. 选 `图层 > 新建调整图层 > 可选颜色`。在 **属性** 里选择色系，或用 **白色、中性色、黑色** 定位明暗范围。
2. **相对** 按分量现有比例增减。洋红为 50% 时，加 **10%** 得 **55%**。**绝对** 直接增加百分点，结果为 **60%**。

![相对与绝对，洋红 50%，相对 +10 → 55%，绝对 +10 → 60%](./assets/diagram.svg)

3. 增加 **青色、洋红、黄色** 分别抑制红、绿、蓝。**黑色** 调节浓度。修正肤色偏红时可在 **红色** 中试青色 **+4%**、洋红 **−6%**。
4. 用 **颜色** 模式保留明度。选中白蒙版，按 **Cmd+I**（Windows **Ctrl+I**）反相，再用白笔刷出调整区域。不同色系需要独立蒙版时分层处理。

![肤色调整，红色，红色，黄色](./assets/settings.svg)
