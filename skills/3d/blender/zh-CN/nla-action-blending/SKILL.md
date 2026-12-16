---
name: blender-nla-action-blending
title: "NLA 动作槽、片段重复与淡入淡出范围"
description: "用通道范围、片段影响力与外插模式控制循环动作和局部动作的叠加。"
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

# NLA 动作槽、片段重复与淡入淡出范围

轨道从下向上求值。上层片段可替换已插帧的通道，其他通道仍取下层动画。

- 在 **非线性动画** 编辑器的活动动作轨道点 **下推动作块**，生成片段并清空活动动作。

- 在 **N → 片段 → 动作剪辑** 确认 **槽** 与源帧范围。片段时长等于源跨度 × **重复** × **回放比例**。比例 **0.8** 使每轮缩短 20%。

- 在空白帧段按 **Shift+A** 添加另一动作，按 **G** 移至较高轨道，与循环片段对齐。

![轨道顺序 · 上层 · 局部动作 · 底层 · 重复三次](./assets/setup-nla.svg)

- 临时覆盖用 **混合 → 替换、外插 → 无**。若选 **保持**，边界姿势会延伸到片段之外。

- 关闭自动混入混出。24 帧片段设 **淡入 6、淡出 6**，中间 12 帧保持完整影响力。

- 下层关键帧被覆盖时，检查轨道上方的活动动作。选中片段按 **Tab** 编辑源动作，再按一次退出。

![片段影响力 · 淡入 6 帧 · 淡出 6 帧](./assets/result-blend.svg)
