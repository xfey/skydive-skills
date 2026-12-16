---
name: kicad-skew-tuning
title: "差分对走线长度差补偿"
description: "单独补偿较短成员，避免两根差分线同时加长。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "调整差分对走线 skew", "差分对", "等长", "相位"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 长度调整"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#length-tuning"
  - title: "KiCad 9.0 · PCB 编辑器 · 设置目标长度与偏差"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#setting_target_length_and_skew"
  - title: "KiCad 9.0 · PCB 编辑器 · 长度调整的注意事项"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#length_tuning_pitfalls_and_tips"
---

# 差分对走线长度差补偿

选择**布线 → 调整差分对走线 skew** 或按 **9**。在识别出的差分对上悬停，查看长度差及目标。

- 长度单位的**偏差**为 `abs(LP − LN)`。两根线分别为 42.6 mm 和 42.0 mm 时，短线增加 0.6 mm 即可等长。

- 在偏差位置附近**单击**短线并沿线移动。新增弯折需要足够空间，以满足与另一根线的间距。

![路径长度不同、仅补偿短线、两线等长](./assets/controls.svg)

- **8** 同时加长耦合差分对。用 **9** 调整剩余长度差，换层或不对称扇出后分别检查两根线。

- **skew 规则**比较匹配集合中的网络。将规则限定到目标差分对，按 **E** 核对调整目标。
