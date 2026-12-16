---
name: powertoys-find-mouse
title: "用查找我的鼠标定位指针"
description: "选择聚光灯触发方式，调整摇动检测或双击 Ctrl 的条件。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["鼠标实用工具", "查找我的鼠标", "聚光灯"]
sources:
  - title: "鼠标实用工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-utilities"
---

# 用查找我的鼠标定位指针

选择聚光灯触发方式，调整摇动检测或双击 Ctrl 的条件。

1. 在 **PowerToys 设置 > 鼠标实用工具 > 查找我的鼠标** 中选择**按左 Ctrl 两次**，连按两次左 **Ctrl**。也可改用右 Ctrl 或自定义快捷键。

2. 两种双击 Ctrl 模式都可要求同时按住 **Win**，减少其他快捷键引起的误触。

3. 选**摇动鼠标**时，降低最小距离或灵敏度系数可让较小的移动也能触发。默认检测间隔为 1000 毫秒。

![触发 — 连按两次左 Ctrl → 聚光灯 — 半径 100 像素 → 关闭 — 单击或按键](./assets/diagram.svg)

4. 设置聚光灯半径、初始缩放和动画持续时间。背景透明度可独立于聚光灯颜色调整桌面暗度。

5. 单击或按任意键关闭。可禁止游戏模式下激活，或在**排除的应用**中每行填写一个程序名。
