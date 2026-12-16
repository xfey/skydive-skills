---
name: after-effects-graph-editor-easing
title: "用图表编辑器做快速起转、缓慢停稳的指针"
description: "在速度图表中调整关键帧影响范围，再用值图表排查指针越过终点后回摆的问题。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [图表编辑器, 缓动, 关键帧速度, 速度图表, 值图表, 动画曲线]
sources:
  - title: "在 After Effects 中应用和控制速度变化"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/speed-between-keyframes/speed.html"
  - title: "Adobe After Effects 中的动画基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animation-basics/animation-basics.html"
  - title: "School of Motion • Tutorial: Intro to the Graph Editor in After Effects"
    url: "https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects"
---

# 用图表编辑器做快速起转、缓慢停稳的指针

让指针在 **1 秒内从 0° 转到 90°**。把速度峰值提前，给后半段留出减速时间。

1. 按 **R**，选中两个 **旋转** 关键帧，按 **F9** 执行 `动画 > 关键帧助手 > 缓动`。两端速度归零，影响均为 **33.33%**。
2. 按 **Shift+F3** 打开图表编辑器，点底部的 **图表类型和选项**，选 **编辑速度图表**。单选首帧，按 **Shift+Cmd+K**（Windows **Shift+Ctrl+K**）打开 **关键帧速度**。
3. 把首帧的 **传出速度** 设为 **0°/秒**、**影响 20%**，末帧的 **传入速度** 设为 **0°/秒**、**影响 65%**。末帧左侧手柄越长，减速持续得越久。

![加大末帧影响后，速度峰值向前移动](./assets/speed.svg)

4. 切换到 **编辑值图表**，勾选 **显示参考图表**。角度曲线最陡的位置对应速度峰值，曲线在 90° 处水平收尾，指针就会停稳。
5. 指针回摆时，检查曲线是否先超过 **90°** 再下降。将末帧左手柄拉到与关键帧等高，或把传入速度重设为 **0**。要延长整个动作，拉开两帧间距。

![角度单调上升与超过目标角度后回摆的曲线对照](./assets/value.svg)
