---
name: premiere-pro-graphic-roll
title: "图形滚动：屏幕外边界、预卷与缓动"
description: "通过滚动属性控制垂直行程、静止区间与加减速，无需位置关键帧。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["滚动", "演职员表", "预卷", "过卷", "属性"]
sources:
  - title: "在 Adobe Premiere 中使用属性面板创建滚动演职员表"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/create-credit-rolls.html"
  - title: "在 Premiere 中使用矢量运动编辑矢量图形"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/edit-vector-graphics-using-vector-motion-effect.html"
---

# 图形滚动：屏幕外边界、预卷与缓动

滚动让图形在时间轴时长内垂直移动，内容高度与可运动时间决定平均速度。

1. 按 **T** 创建多行图形。在**节目监视器**取消选择单独图层，选时间轴图形剪辑，打开**窗口 > 属性**。

2. 勾选**滚动**。拖动**文档视图**中的蓝色滚动条可编辑屏外内容，播放头保持原位。

3. **从屏幕外开始**使内容从下方进入，**在屏幕外结束**使其从上方离开。关闭相应选项可让端点留在画内。

![剪辑时间内的垂直运动](./assets/controls.svg)

4. 用**预卷**和**过卷**指定首尾静止时间。运动时间等于剪辑时长减去这两段，拉长剪辑可减慢滚动。

5. 用**缓入**与**缓出**设置起止缓动，匀速滚动时两者设零。**柔化**可让移动文字看起来更平滑。
