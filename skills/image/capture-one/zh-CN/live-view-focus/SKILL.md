---
name: capture-one-live-view-focus
title: "实时取景对焦测量与包围拍摄序列"
description: "实时取景在可移动框内测量反差。对焦控制与测量功能取决于机身和镜头。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["实时取景", "对焦测量", "焦点堆栈", "包围曝光", "Live View", "Focus Meter", "Camera Focus", "Focus Stacking", "Exposure Bracketing"]
sources:
  - title: "Live View workflow overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002566797-Live-View-workflow-overview"
  - title: "Camera Focus in Live View mode"
    url: "https://support.captureone.com/hc/en-us/articles/360002833097-Camera-Focus-in-Live-View-mode"
  - title: "Focusing manually in Focus Meter"
    url: "https://support.captureone.com/hc/en-us/articles/360002567257-Focusing-manually-in-Focus-Meter"
  - title: "Exporting sequences to Helicon Focus for focus stacking"
    url: "https://support.captureone.com/hc/en-us/articles/360002538538-Exporting-sequences-to-Helicon-Focus-for-focus-stacking"
  - title: "HDR merging overview"
    url: "https://support.captureone.com/hc/en-us/articles/4410014730257-HDR-merging-overview"
---

# 实时取景对焦测量与包围拍摄序列

实时取景在可移动框内测量反差。对焦控制与测量功能取决于机身和镜头。

1. 选**窗口 > 实时取景**，或点**相机**中的摄像机图标。在**相机对焦**中按住中央 AF 键，或用箭头分步遥控对焦。

2. 启用**对焦测量**，点选纹理细节，拖框可移位。转动对焦环越过白条峰值，再回转到橙色精细读数最大处。

![对焦区域 (测量反差) · 对焦测量 (峰值与精细刻度) · 焦点序列 (由近至远)](./assets/controls.svg)

3. 焦点堆栈时固定曝光，逐张移动焦平面并保留景深重叠。选中序列，通过 **Helicon Focus** 插件交给外部软件合成。

4. 包围曝光时固定焦点、光圈和感光度，逐张改变快门速度。选中 RAW 序列，用**图像 > 合并为 HDR**。
