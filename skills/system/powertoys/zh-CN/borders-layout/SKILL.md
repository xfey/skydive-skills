---
name: powertoys-borders-layout
title: "排列无边框鼠标设备并设置跨屏快捷键"
description: "匹配实体位置，限定边缘切换条件，并直接跳到指定电脑。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["无边框鼠标", "轻松鼠标", "布局矩阵"]
sources:
  - title: "无边框鼠标 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-without-borders"
---

# 排列无边框鼠标设备并设置跨屏快捷键

匹配实体位置，限定边缘切换条件，并直接跳到指定电脑。

1. 进入 **PowerToys 设置 > 无边框鼠标 > 设备布局**。启用设备单行排列，或取消勾选改用 2 × 2 矩阵。

2. 按实际位置拖动计算机图标。**鼠标环绕**可让指针越过最外侧边缘后返回第一台。

3. 在 **Easy Mouse** 中选择自由穿越，或要求到达边缘时按住 **Shift** 或 **Ctrl**。阻止在屏幕角落切换可避免误触。

![布局 — 单行或 2 × 2 → 边缘切换 — Shift 或 Ctrl → 直达第三台 — Ctrl + Alt + 3](./assets/diagram.svg)

4. 可在全屏应用中禁用 Easy Mouse，并在忽略的全屏应用列表中添加例外。各屏分辨率不同时可尝试相对移动。

5. 将计算机间切换快捷方式设为 **Ctrl+Alt+数字**，此时 **Ctrl+Alt+3** 切至第三台。多计算机模式会将输入同时发送到所有已连接电脑。
