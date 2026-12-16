---
name: unity-animation-dopesheet
title: "动画窗口关键帧表（Dopesheet）录制与关键帧时序"
description: "录制属性变化、同步移动多轨关键帧或拉伸时间范围，保留数值。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Animation Window", "Dopesheet", "Record", "Preview"]
sources:
  - title: "Unity 6 · 动画化游戏对象"
    url: "https://docs.unity3d.com/cn/current/Manual/animeditor-AnimatingAGameObject.html"
  - title: "Unity 6 · 关键帧清单 (Dopesheet) 模式中的关键点操作"
    url: "https://docs.unity3d.com/cn/current/Manual/animeditor-AdvancedKeySelectionAndManipulation.html"
---

# 动画窗口关键帧表（Dopesheet）录制与关键帧时序

**Window → Animation → Animation** · **⌘6** (Ctrl+6)

录制属性变化、同步移动多轨关键帧或拉伸时间范围，保留数值。

- 选场景对象，从剪辑列表选择可编辑剪辑，或单击 **Create** 保存新剪辑。

- 在 **Dopesheet** 用 **Add Property** 添加通道。展开变换组查看各轴，顶部汇总行集合同时刻的键。

- **Preview** 随拖动采样剪辑。**Record** 将检视面板或场景中支持的改动记到播放头位置。其他调整前关闭录制。

![Record 属性关键帧 · Summary 同步移动 · Retime 缩放间隔](./assets/controls.svg)

- 修改下一姿势前先移动播放头。未录制时选中属性，用菱形 **Add Keyframe** 手动插入保持值的键。

- 拖汇总菱形可移动该时刻所有键。框选局部只改变特定通道时序。

- 拖多键选区的时间范围控制柄缩放间距。**Samples** 为 30 时，相隔 15 帧即 0.5 秒。
