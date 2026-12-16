---
name: powertoys-mouse-highlighter
title: "用鼠标荧光笔区分单击与拖动"
description: "为主次按键分配颜色，调整常驻高亮或波纹时长。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["鼠标实用工具", "鼠标荧光笔", "波纹"]
sources:
  - title: "鼠标实用工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-utilities"
---

# 用鼠标荧光笔区分单击与拖动

为主次按键分配颜色，调整常驻高亮或波纹时长。

1. 启用 **PowerToys 设置 > 鼠标实用工具 > 鼠标荧光笔（Mouse Highlighter）**。按 **Win+Shift+H** 切换高亮，或设为启动时自动激活。

2. 分别设置对比明显的主按钮与辅助按钮高亮颜色。主次键定义遵循 Windows 的主按钮设置。

3. 在**聚光灯**或**圆形突出显示**模式下设置常驻颜色和半径。淡出延迟决定何时开始，持续时间决定淡出多久。

![激活 — Win + Shift + H → 波纹尺寸 — 10–300 像素 → 持续时间 — 60–2000 毫秒](./assets/diagram.svg)

4. 在**波纹**中设定 10–300 像素的大小、0.15–1.35 的强度与 60–2000 毫秒的持续时间。连续点击时可缩短时长。

5. 开启按住时跟随光标以标示拖动过程，开启释放右键时显示十字线以标示右键拖动终点。
