---
name: powertoys-zones-rotate
title: "用 FancyZones 跨显示器轮换窗口"
description: "预览整组窗口向相邻屏幕轮换，并区分单窗口移动方式。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["FancyZones", "轮换窗口", "多显示器"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/fancyzones"
---

# 用 FancyZones 跨显示器轮换窗口

预览整组窗口向相邻屏幕轮换，并区分单窗口移动方式。

1. 在 **PowerToys 设置 > FancyZones** 启用跨显示器轮换窗口。此操作需要多台显示器。

2. 按住**旋转模式快捷键**，默认为 **Alt+X**。选择方向时保持按住该组合。

3. 按 **←** 或 **→** 预览所有打开的窗口向该方向轮换一个显示器后的分布。

![进入模式 — 按住 Alt + X → 预览 — 左或右方向键 → 执行 — 松开按键](./assets/diagram.svg)

4. 看清各窗口的目标屏幕后松开模式快捷键，各组窗口会一同换屏。

5. 只移动当前窗口时按 **Win+Shift+←/→**。即使 FancyZones 覆盖了贴靠方向键，此组合仍由 Windows 处理。
