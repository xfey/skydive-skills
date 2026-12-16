---
name: powertoys-mouse-hide
title: "键入时或空闲后自动隐藏光标"
description: "组合键盘与空闲触发条件，区分哪些输入可恢复光标。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["鼠标实用工具", "自动隐藏光标", "空闲延迟"]
sources:
  - title: "鼠标实用工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-utilities"
---

# 键入时或空闲后自动隐藏光标

组合键盘与空闲触发条件，区分哪些输入可恢复光标。

1. 进入 **PowerToys 设置 > 鼠标实用工具 > 自动隐藏光标 > 激活**，开启至少一个触发条件。

2. **键盘输入后隐藏**响应实际键入。单独按 **Ctrl** 等修饰键或软件生成的键盘事件不会触发。

3. 打开指针空闲后隐藏，将**空闲延迟**设为 1–60 秒，初始值为 5 秒。

![键入 — 输入后隐藏 → 空闲 — 1–60 秒 → 恢复 — 移动或滚动](./assets/diagram.svg)

4. 明显移动、单击或滚动滚轮可恢复指针。低于抖动阈值的小幅移动会被忽略。

5. 此工具暂时替换系统光标形状。禁用后恢复原光标方案。应用自行绘制的指针仍可能显示。
