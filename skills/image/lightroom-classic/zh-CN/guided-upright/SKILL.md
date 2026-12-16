---
name: lightroom-classic-guided-upright
title: "引导式 Upright、投影与锁定裁剪"
description: "变换通过自动分析或两到四条参考线校正透视。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["变换", "引导式 Upright", "投影", "锁定裁剪"]
sources:
  - title: "如何使用 Lightroom CC 2015.6 校正照片中扭曲的水平透视和垂直透视"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/guided-upright-perspective-correction.html"
  - title: "如何在 Lightroom Classic 中修饰照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/retouch-photos.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# 引导式 Upright、投影与锁定裁剪

先在**修改照片**启用镜头配置文件，再打开**变换**。若之后改了镜头校正，点变换面板中的**更新**重新分析。

1. **水平**校正倾斜，**垂直**兼顾纵向透视，**完全**校正双轴，**自动**综合平衡。按住 **Option**（Windows **Alt**）选模式可保留已有裁剪与变换。
2. 按 **Shift+T** 启用**引导式 Upright**，沿两条应当垂直的长边画线。第二条线完成即校正。需要时再加一两条真实水平线。

![汇聚边缘 · 两条参考线 · 锁定裁剪](./assets/controls.svg)

3. 拖端点微调对齐。用**长宽比**恢复比例，**投影**缓解广角边缘的拉伸。用 **X/Y 偏移**重新构图。
4. 勾选**锁定裁剪**去除空边。损失过多时先减小校正量或重新定位，再用**缩放**填补剩余空隙。

![垂直线汇聚 · 校正后平行](./assets/comparison.png)
