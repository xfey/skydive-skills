---
name: unity-animator-transitions
title: "动画器过渡条件、退出时间与中断"
description: "以归一化时间限制过渡，决定哪些竞争过渡可以打断混合。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Animator", "Exit Time", "Interruption Source", "Conditions"]
sources:
  - title: "Unity 6 · 动画过渡"
    url: "https://docs.unity3d.com/cn/current/Manual/class-Transition.html"
  - title: "Unity 6 · 动画器 (Animator) 窗口"
    url: "https://docs.unity3d.com/cn/current/Manual/AnimatorWindow.html"
---

# 动画器过渡条件、退出时间与中断

**Window → Animation → Animator**

以归一化时间限制过渡，决定哪些竞争过渡可以打断混合。

- 打开 Animator Controller，将剪辑拖到画布生成状态。右键状态选 **Make Transition** 后点目标。选择箭头在检视面板编辑过渡。

- 在 **Parameters** 建浮点、布尔或触发器参数，到 **Conditions** 添加判断。同一箭头的条件须全部满足，或逻辑可用多条过渡。

- **Has Exit Time** 限定评估时机。循环源的 0.75 每轮都会到达，2.5 则在两轮半时仅检查一次。

![Exit 0.75 时机限制 · Duration 交叉淡化 · Interrupt 候选顺序](./assets/controls.svg)

- 立即响应参数时关闭该项。**Fixed Duration** 按秒计时，关闭则按源时长比例。**Transition Offset** 偏移目标起始相位。

- **Interruption Source** 按设定顺序从当前状态、下一状态或二者入队。即使选 None，仍优先考虑 Any State。

- 开启 **Ordered Interruption** 后，遇到当前过渡或首个有效候选即停止搜索。关闭后允许后续有效候选中断。
