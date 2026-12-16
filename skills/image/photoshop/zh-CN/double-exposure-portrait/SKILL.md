---
name: photoshop-double-exposure-portrait
title: "双重曝光的滤色混合与剪贴蒙版控制"
description: "用底层透明度限制第二幅影像的范围，以色阶和蒙版控制亮部叠加。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [双重曝光, 滤色, 剪贴蒙版, 剪影]
sources:
  - title: "Photoshop 中的混合模式说明 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
  - title: "在桌面版 Photoshop 中创建和管理剪贴蒙版 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/create-and-manage-clipping-masks.html"
  - title: "How to make Double Exposure with custom brushes in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-make-double-exposure-with-custom-brushes-in-photoshop/"
---

# 双重曝光的滤色混合与剪贴蒙版控制

**滤色** 按归一化通道值计算 **1 − (1 − A)(1 − B)**。黑色保持另一层原值，白色输出白色。底图暗部最容易显出叠加层细节。

1. 用 `选择 > 主体` 和 **添加图层蒙版** 限定轮廓。在底层下方添加 **纯色** 填充，控制轮廓外的背景。
2. 用 `文件 > 置入嵌入对象` 把第二幅影像放在上方。按 **Option+Cmd+G**（Windows **Alt+Ctrl+G**） **创建剪贴蒙版**，上层设 **滤色**。
3. 按 **Cmd+T**（Windows **Ctrl+T**）单独变换叠加层。把上层暗区对准底图需要保留的细节。

![滤色合成，底层轮廓，第二幅影像，双重曝光](./assets/diagram.svg)

4. 在叠加层加蒙版。黑色露出底图，灰色减弱叠加，白色恢复混合。用 **流量 10–20%** 逐步过渡。
5. 叠加后暗部泛灰时，选中上层智能对象缩略图，按 **Cmd+L**（Windows **Ctrl+L**）打开 **色阶**。把黑场输入往 **15–30** 调，让浅暗部变黑，减少滤色提亮。

![图层顺序，第二幅影像，底图，纯色](./assets/settings.svg)

![双重曝光插画前后对比](./assets/before-after.png)
