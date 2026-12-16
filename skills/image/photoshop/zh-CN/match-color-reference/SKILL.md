---
name: photoshop-match-color-reference
title: "匹配颜色的源图、目标图与选区统计"
description: "用两张照片中的对应区域计算匹配颜色，再把结果应用到整张目标图。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [匹配颜色, 参考图, 图像统计, 渐隐]
sources:
  - title: "在 Photoshop 中匹配图像之间的颜色 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/selective-color-adjustments/match-color-between-two-images.html"
  - title: "在 Photoshop 中匹配图层之间的颜色 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/adjust-color/selective-color-adjustments/match-color-of-two-layers-in-the-same-image.html"
  - title: "How to match colors between images in Photoshop the easy way - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-match-colors-between-images-in-photoshop-the-easy-way/"
---

# 匹配颜色的源图、目标图与选区统计

在 RGB 文档中，**匹配颜色** 以源图为参考，修改当前目标图层。取样选区和调整生效的区域可以分开控制。

1. 在源文档用 **套索工具（L）** 选有代表性的明暗范围，保留选区。按整张源图统计时跳过这一步。
2. 在目标文档按 **Cmd+J**（Windows **Ctrl+J**）复制像素层。选中对应区域，打开 `图像 > 调整 > 匹配颜色`，或按 **Cmd+F**（Windows **Ctrl+F**）搜索 `匹配颜色`。
3. 在 **图像统计** 里把 **源** 设为参考文档，**图层** 选 **合并**。勾选 **使用源中的选区计算颜色** 和 **使用目标中的选区计算调整**。

![匹配取样，参考区，目标区，全图结果](./assets/diagram.svg)

4. 勾选 **应用调整时忽略选区** 让结果作用于全图。关闭时只修改目标选区。
5. **亮度** 调整明暗，**颜色强度** 控制饱和度。两者范围均为 **1–200**，默认 **100**。提高 **渐隐** 恢复更多原色。**中和** 可消除色偏。

![图像统计，源选区，目标选区，忽略选区](./assets/settings.svg)
