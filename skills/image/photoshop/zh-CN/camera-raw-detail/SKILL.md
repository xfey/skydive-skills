---
name: photoshop-camera-raw-detail
title: "Camera Raw 细节面板的降噪与超级分辨率"
description: "区分原尺寸降噪与宽高各放大两倍的增强方式，核对输出像素尺寸。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [Camera Raw, 降噪, 超级分辨率, 原片, 放大]
sources:
  - title: "Use Raw Details and Super Resolution in Adobe Camera Raw | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/edit-and-enhance-images/sharpening-and-noise/enhance.html"
  - title: "在 Adobe Camera Raw 中打开、处理和保存图像 | Camera Raw"
    url: "https://helpx.adobe.com/cn/camera-raw/desktop/get-started/overview-and-setup/navigate-open-save-images-camera.html"
  - title: "Photoshop 中的图像大小、分辨率和重新采样 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/crop-resize-transform/resize-adjust-resolution/image-size-resolution-and-resampling.html"
---

# Camera Raw 细节面板的降噪与超级分辨率

从 `文件 > 打开` 载入相机原片。超级分辨率在打开原片时的 Camera Raw 对话框中提供，`滤镜 > Camera Raw 滤镜` 里没有这项功能。

1. 在 Camera Raw 中打开 **编辑 > 细节**，放大到 **100%**，对照平滑区域的噪点与细节区域的纹理。
2. 对支持的原始文件启用 **降噪**。从 **数量 35** 开始，细节粘连时降低数值。降噪后再判断锐化量。
3. 需要放大时对原图启用 **超级分辨率**。宽高各变为原来的 **2 倍**，总像素数变为 **4 倍**。增强后的图像不能再次应用超级分辨率。

![细节对照，高感噪点，降噪，宽度加倍](./assets/diagram.svg)

4. 旧版 Camera Raw 可右键单击胶片栏缩略图，选 **增强**，应用所需选项后继续处理增强生成的 DNG。
5. 把结果打开到 Photoshop，按 **Option+Cmd+I**（Windows **Alt+Ctrl+I**）进 **图像大小**，关闭 **重新采样** 查看尺寸，避免二次插值。

![超级分辨率，宽，高，像素数](./assets/settings.svg)
