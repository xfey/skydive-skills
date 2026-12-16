---
name: after-effects-path-follow-controller
title: "路径跟踪：空对象进度与切线定向"
description: "让图层跟随路径位置与切线方向，用同一进度控制修剪路径。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["从路径创建空值", "跟踪路径", "自动定向", "进度"]
sources:
  - title: "为位置属性和路径创建空对象"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/null-controllers/create-nulls-for-positional-properties-and-paths.html"
  - title: "管理形状路径和蒙版并对其进行动画制作"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
---

# 路径跟踪：空对象进度与切线定向

跟踪空对象根据当前曲线计算运动。路径点控制器则由空对象驱动各顶点。

1. 在时间轴内选择带秒表的贝塞尔 **路径** 或 **蒙版路径** 属性。形状路径尽量保持组内默认变换。

2. 打开 `窗口 > Create Nulls From Paths.jsx`，点 **跟踪路径**（英文脚本中为 **Trace Path**）。支持原生命令的版本可按住 **Control** 单击路径属性（Windows **右击**），选 **沿路径进行空对象追踪**。

![沿切线转向、0%、50%、100%](./assets/diagram.svg)

3. 打开所生成空对象的 **效果控件**。单程运动关闭 **循环**，把生成的 **进度** 关键帧调到两秒内从 **0%** 走到 **100%**。

4. 用 **向后平移（锚点）工具（Y）** 设置子层附着点，指定空对象为父级。局部 **位置** 归零，调整局部 **旋转** 使朝向对齐切线。

5. 修改路径手柄可改变运动方向，进度关键帧保持不变。若要同步描边，在相同路径添加 **修剪路径**，用表达式关联器把 **结束** 链接到 **进度**。
