---
name: photoshop-photomerge-panorama
title: "Photomerge 全景投影、对齐与接缝蒙版"
description: "选择全景投影方式，校正边角失光，用图层蒙版控制重叠区过渡。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [Photomerge, 全景接片, 圆柱, 接缝]
sources:
  - title: "在 Photoshop 中使用 Photomerge 创建全景图像 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/clean-restore-images/create-panoramic-images-with-photomerge.html"
  - title: "在 Photoshop 中使用 Photomerge 创建全景图像 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/clean-restore-images/get-started-with-photomerge.html"
  - title: "LFL #77 How to make Panoramas in Photoshop and Lightroom Masterclass - PhotoshopCAFE"
    url: "https://photoshopcafe.com/lfl-77-make-panoramas-photoshop-lightroom-masterclass/"
---

# Photomerge 全景投影、对齐与接缝蒙版

相邻画面重叠约 **40%**。锁定曝光和白平衡，绕镜头入瞳旋转可减小前景视差。

1. 选 `文件 > 自动 > Photomerge`，载入同一组照片，勾选 **混合图像**。
2. **自动** 由软件选择布局。**透视** 以中间帧为参照。**圆柱** 减少宽幅两端拉伸。**球面** 适合多排接片。**重新定位** 只移动，不缩放。
3. 边角仍偏暗时勾 **晕影去除**。先关闭 **内容识别填充透明区域**，便于裁切前查看投影边界。

![全景拼接，重叠 40%，人物被切开，接缝绕行](./assets/diagram.svg)

4. 按住 **Shift** 单击相邻蒙版缩略图，暂时停用蒙版。找到细节完整的一帧，再恢复两张蒙版。
5. 在保留帧的蒙版上刷白，在另一张蒙版的对应区域内刷黑。留少量重叠以免接缝透明。按 **C** 裁切。

![投影方式，透视，圆柱，球面](./assets/settings.svg)
