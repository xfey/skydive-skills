---
name: premiere-pro-keyframe-interpolation
title: "关键帧插值：时间缓动与空间路径"
description: "分别控制属性变化速率与运动路径形状。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["关键帧", "时间插值", "空间插值", "贝塞尔"]
sources:
  - title: "改变 After Effects 中的关键帧插值"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/control-effects-and-transitions-using-keyframes/change-keyframe-interpolation-method.html"
  - title: "在 Premiere Pro 中创建和调整贝塞尔关键帧"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/control-effects-and-transitions-using-keyframes/control-effect-changes-using-bezier-keyframe-interpolation.html"
  - title: "在 Premiere Pro 中编辑关键帧图形"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/control-effects-and-transitions-using-keyframes/edit-keyframes-graphs.html"
---

# 关键帧插值：时间缓动与空间路径

时间插值控制数值随时间的变化，空间插值控制位置点之间的路线。

1. 按 **Shift+5** 打开**效果控件**。展开**运动**，开启**位置**秒表，在后续帧修改位置。水平拖动关键帧改变用时。

2. 右键关键帧选**时间插值**。**线性**在相邻数值之间匀速变化，**定格**保持当前值直到下一关键帧。

3. 出发帧用**缓出**，到达帧用**缓入**。展开属性曲线，拖动手柄改变加速度，保留端点时间。

![固定端点下的数值与时间](./assets/controls.svg)

4. 对**位置**选**空间插值 > 线性**得到直线段。选**贝塞尔**后点**运动**，可在**节目监视器**拖路径手柄。

5. **自动贝塞尔**随相邻帧变化重算切线。**连续贝塞尔**联动两侧方向以保持平滑。普通**贝塞尔**可分别调节切线。
