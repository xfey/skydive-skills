---
name: powertoys-zones-keys
title: "用 Windows 贴靠键在 FancyZones 中移动窗口"
description: "按编号或方位移动窗口，扩展到多个区域并切换同区窗口。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["FancyZones", "Windows 贴靠", "区域索引"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/fancyzones"
---

# 用 Windows 贴靠键在 FancyZones 中移动窗口

按编号或方位移动窗口，扩展到多个区域并切换同区窗口。

1. 在 **PowerToys 设置 > FancyZones** 打开覆盖 Windows 贴靠快捷键的选项，激活要移动的窗口。

2. 在移动窗口的依据中选**区域索引**。**Win+←/→** 按区域编号移动，**Win+↑/↓** 保留 Windows 原有行为。

3. 选择**相对位置**后，**Win+方向键** 支持四向移动。此模式下 **Win+Ctrl+Alt+方向键** 可向相邻分区扩展。

![按编号 — Win + ← / → → 按方位 — 四个方向键 → 同一区域 — Win + PgUp / PgDn](./assets/diagram.svg)

4. 启用跨所有监视器在区域间移动窗口，便可越过当前屏幕。**Win+Shift+←/→** 仍可将窗口送至相邻屏幕。

5. 启用**在当前区域的窗口之间切换**，按 **Win+PgUp** 或 **Win+PgDn** 将同区其他窗口切到前台。
