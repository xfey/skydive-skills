---
name: blender-nla-action-blending
title: "在 NLA 循环行走上叠加挥手动作"
description: "让原地行走循环播放，在上层淡入淡出挥手动作，避免基础姿势被锁住。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["非线性动画", "NLA", "动作", "片段混合", "下推"]
sources:
  - title: "Blender 4.5 · 片段"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/nla/strips.html"
  - title: "Blender 4.5 · 侧栏"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/nla/sidebar.html"
  - title: "Blender 4.5 · 轨迹"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/nla/tracks.html"
  - title: "Blender 4.5 · 动作"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/actions.html"
  - title: "Blender 5.0 · 侧栏"
    url: "https://docs.blender.org/manual/zh-hans/5.0/editors/nla/sidebar.html"
---

# 在 NLA 循环行走上叠加挥手动作

同一骨架准备两个动作。**Walk** 原地循环，**Wave** 只给必要的上身控制器插帧。

1. 激活 Walk，打开 **非线性动画**，在动作轨道点 **下推动作块**，生成片段并腾出活动动作槽。
2. 选片段，在`N → 片段 → 动作剪辑`确认骨架 **槽** 与源帧范围，设 **重复 3、回放比例 1.0**。比例 **0.8** 会让每步时间缩短 20%。
3. 在 NLA 编辑器将播放头移至 Walk 之后，按 **Shift+A** 选 **Wave**，把片段拖到 Walk 上方轨道。按 **G** 移到第二次迈步附近，确认动作槽。

![轨道顺序 · 上层 · 挥手 · 底层 · 行走三次](./assets/setup-nla.svg)

4. 上层片段设 **外插 → 无、混合 → 替换**。腿部通道没插帧，会沿用 Walk。
5. 关闭自动混入混出。24 帧挥手片段可设 **淡入 6、淡出 6**，中段达到完整影响力。
6. 挥手前后行走停顿时，排查 **保持** 外插以及轨道顶端的活动动作。选片段按 **Tab** 编辑源动作，再按 **Tab** 退出。

![挥手影响力 · 淡入 6 帧 · 淡出 6 帧](./assets/result-blend.svg)
