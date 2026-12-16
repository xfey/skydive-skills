---
name: audacity-sample-drawing
title: "多功能工具切换与逐点绘制"
description: "根据指针位置切换工具，用修饰键逐采样点修正尖峰。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["绘制工具", "多功能工具", "波形"]
sources:
  - title: "Audacity Manual · Multi-Tool"
    url: "https://manual.audacityteam.org/man/multi_tool.html"
  - title: "Audacity Manual · Draw Tool"
    url: "https://manual.audacityteam.org/man/draw_tool.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 多功能工具切换与逐点绘制

绘制直接改写波形采样值。放大到能看清单个圆点才能操作。

1. 按 **F6** 切换 `多功能工具`。在波形空白处拖选，在包络边界附近调增益，在可见采样连线附近绘制。

2. 要固定使用铅笔，按 **F3** 选 `绘制工具`。在轨道菜单选 `波形`，水平放大到采样点分开。

3. 从尖峰一侧完好的采样点拖至另一侧，沿原有斜率绘制，避免再造尖角。

![采样尖峰 F3，单点移动 Cmd / Ctrl，平滑轮廓 顺着斜率](./assets/diagram.svg)

4. 按下鼠标前按住 **⌘**（**Ctrl**），即使指针横向滑动也只改一个采样点。

5. 按住 **⌥**（Windows 用 **Alt**，Linux 用 **Ctrl+Alt**）扫过一组点以平滑局部落差。按 **F1** 回到 `选择工具`。
