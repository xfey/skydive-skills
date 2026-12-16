---
name: autocad-raster-images
title: "光栅图像附着、剪裁与边框输出"
description: "定位链接图像，在不重采样的情况下裁切显示范围。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光栅图像", "IMAGEATTACH", "IAT", "ICL", "IMAGECLIP", "IMAGEFRAME", "ALIGN", "FRAME"]
sources:
  - title: "AutoCAD · IMAGEATTACH（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0F75E36F-6138-424C-9510-5847CE1D8852.htm"
  - title: "AutoCAD · IMAGECLIP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9D652E1A-29F8-49BC-ABCC-37B9F1C7A1D0.htm"
  - title: "AutoCAD · IMAGEFRAME（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D736B7E4-92C8-41DF-899D-622DB58D09F3.htm"
  - title: "AutoCAD for Mac · IMAGEATTACH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0F75E36F-6138-424C-9510-5847CE1D8852.htm"
---

# 光栅图像附着、剪裁与边框输出

`IMAGEATTACH`（`IAT`）（Mac **Insert → Raster Image Reference**）选择文件与路径类型。指定插入点、比例和旋转，主图中保存链接。

- 用 `ALIGN` 指定两对源点与目标点，再选**是**按已知距离缩放并旋转。拾取精度受像素限制。

- `IMAGECLIP`（`ICL`） → 选边框 → **新建边界** → **矩形**或**多边形**。在与图像平行的平面定义边界。

![原始像素 · 多边形剪裁 · 反向](./assets/controls.svg)

- 用**反向剪裁**遮住内部。**关**保留遮罩并恢复完整图像。**删除**移除边界。

- `IMAGEFRAME=2` 显示可选择但不打印的边框。1 打印，0 隐藏。`FRAME` 可重置该值。传递 DWG 时一并提供图像文件。
