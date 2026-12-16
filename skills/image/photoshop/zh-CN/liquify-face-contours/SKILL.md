---
name: photoshop-liquify-face-contours
title: "液化的人脸识别、冻结蒙版与局部重建"
description: "独立调整识别到的五官，用压力控制轮廓变形，以冻结蒙版保护邻近区域。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [液化, 人脸识别液化, 冻结蒙版, 向前变形]
sources:
  - title: "在 Photoshop 中使用液化滤镜应用扭曲效果 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/use-liquify-to-distort-an-image.html"
  - title: "Photoshop 中液化滤镜的冻结和解冻区域 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/freeze-or-thaw-areas.html"
  - title: "Face Aware Liquify in photoshop, change a face to look like someone else - PhotoshopCAFE"
    url: "https://photoshopcafe.com/tutorials/face-aware-liquify-photoshop-CC-change-face-look-like-someone-else"
---

# 液化的人脸识别、冻结蒙版与局部重建

人脸控件调整识别到的五官，画笔工具移动笔尖覆盖的像素。冻结蒙版可保护不应变形的区域。

1. 选 `图层 > 智能对象 > 转换为智能对象`，按 **Shift+Cmd+X**（Windows **Shift+Ctrl+X**）打开 `滤镜 > 液化`。人脸检测需要图形处理器。
2. 选 **脸部工具（A）**，在 **人脸识别液化 > 选择人脸** 指定目标。拖动画面手柄或调对应滑块。链接双眼控件可同步调整两侧。
3. 用 **冻结蒙版工具（F）** 刷出保护区。用 **解冻蒙版工具（D）** 局部解除保护。切换 **显示蒙版** 查看边界。

![轮廓控制，原始轮廓，冻结区域，向前变形](./assets/diagram.svg)

4. **向前变形工具（W）** 沿拖动方向推动像素。笔刷略宽于调整范围，**压力 10–20** 起步。降低 **密度** 可减弱笔尖边缘的影响。
5. 用 **重建工具（R）** 局部恢复，或点 **恢复全部** 重置网格。切换 **预览** 对比后提交。双击 **智能滤镜** 下的 **液化** 可重调。

![液化工具，A，F · D，W · R](./assets/settings.svg)
