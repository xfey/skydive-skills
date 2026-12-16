---
name: kicad-power-flags
title: "电源网络命名与 PWR_FLAG 驱动标记"
description: "区分电源网络的全局名称与 ERC 对电源输出的要求。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "电源符号", "PWR_FLAG", "电源输入", "ERC"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 电源符号"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#power-symbols"
  - title: "KiCad 9.0 · 原理图编辑器 · PWR_FLAG"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#pwr-flag"
  - title: "KiCad 9.0 · 原理图编辑器 · 电源引脚和电源标志"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#power-pins-and-power-flags"
---

# 电源网络命名与 PWR_FLAG 驱动标记

在原理图编辑器按 **P** 使用**放置 → 放置电源符号**。选定电源，将连接点捕捉到连线或引脚端点。

- 在 KiCad 8 和 9 中，**值**决定全局网络名。修改已放置电源符号的值会改变它所连接的电源网络。

- **电源输入**引脚需要驱动。即使已标明电源网络名称，供电连接器的无源引脚仍不具备电源输出属性。

![电源网络名、电源输出、共用结点](./assets/controls.svg)

- `power` 库的 **PWR_FLAG** 提供一个电源输出引脚。将它放到确由外部供电且缺少此类引脚的网络上，必要时也标记回流网络。

- 用**检查 → 电气规则检查 (ERC)** 区分缺少驱动与输出冲突。已定义为电源输出的稳压器输出端通常无需标记。
