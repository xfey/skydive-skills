---
name: powerpoint-motion-paths
title: "动作路径锚点、自定义曲线与反转"
description: "按对象中心定位路径端点，衔接多段移动。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [动作路径, 反转路径方向, 编辑顶点, 锁定]
sources:
  - title: "添加动作路径动画效果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/add-a-motion-path-animation-effect"
  - title: "Motion Path Animations: Lock and Unlock Paths for Motion Path Animations in PowerPoint - Presentations Glossary | Indezine"
    url: "https://presglossary.indezine.com/powerpoint-lock-unlock-motion-path-animations/"
---

# 动作路径锚点、自定义曲线与反转

选中对象。Mac 打开`动画 > 路径动画`（Windows 用`动画 > 添加动画 > 动作路径`）。选择直线、弧线或自定义路径。

1. 自定义曲线时依次单击转折点，双击结束。右键单击路径选**编辑顶点**修改弯曲度。拖动路径本身可整体平移。

2. 绿色标记对应对象中心的起点，红色标记对应终点。拖动端点改变距离。`效果选项 > 反转路径方向`交换两端。

![起点、编辑顶点、终点](./assets/motion-paths.svg)

3. Windows 的**效果选项 > 锁定**让对象移动时路径留在页面原位，**未锁定**则让路径跟随对象。

4. 要连续移动，将第二条路径的绿点对准第一条的红点，选**上一动画之后**。如提供**平滑结束**和**平滑开始**，调低两者可减轻接点处的停顿感。
