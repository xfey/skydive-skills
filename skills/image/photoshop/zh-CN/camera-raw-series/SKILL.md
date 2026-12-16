---
name: photoshop-camera-raw-series
title: "Camera Raw 设置同步与智能对象独立副本"
description: "给同组照片同步公共校正，再对一张原片做两套独立显影。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [Camera Raw, 同步, 胶片栏, 原片智能对象, 二次显影]
sources:
  - title: "在 Adobe Camera Raw 中打开、处理和保存图像 | Camera Raw"
    url: "https://helpx.adobe.com/cn/camera-raw/desktop/get-started/overview-and-setup/navigate-open-save-images-camera.html"
  - title: "管理 Adobe Camera Raw 设置 | Camera Raw"
    url: "https://helpx.adobe.com/cn/camera-raw/desktop/get-started/overview-and-setup/camera-raw-settings.html"
  - title: "在 Photoshop 中复制智能对象 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/smart-objects/duplicate-an-embedded-smart-object.html"
---

# Camera Raw 设置同步与智能对象独立副本

按光线条件分组。同一组白平衡可以共用，各帧曝光和局部蒙版往往不同。

1. 在 `文件 > 打开` 多选原片。点 Camera Raw 胶片栏的一张参考片，调整 **白平衡、光学** 和曲线。
2. 保持参考片为活动图像，在胶片栏按 **Cmd+A**（Windows **Ctrl+A**）全选。从胶片栏菜单选 **同步设置**，包含白平衡、曲线和镜头校正，取消裁剪、曝光和蒙版。
3. 单选其中一张调整曝光。按住 **Shift** 点 **打开对象**，把原片参数带入 Photoshop。

![原片显影，参考片，同步后的照片，独立调整](./assets/diagram.svg)

4. 选 `图层 > 智能对象 > 通过拷贝新建智能对象`。双击新缩略图，调整 **高光** 后点 **确定**，只有副本更新。
5. 在副本上按住 **Option**（Windows **Alt**）单击 **添加图层蒙版**，刷白局部显示第二套显影。若需共用原片参数，改用 **Cmd+J**（Windows **Ctrl+J**）复制。

![调整范围，白平衡，曝光，局部高光](./assets/settings.svg)
