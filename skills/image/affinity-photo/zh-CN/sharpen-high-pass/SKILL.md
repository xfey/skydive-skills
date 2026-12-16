---
name: affinity-photo-sharpen-high-pass
title: "清晰度、钝化蒙版与高通锐化"
description: "选择局部对比、带阈值的边缘锐化或中性灰细节图层。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["锐化", "阈值", "清晰度", "钝化蒙版", "高通"]
sources:
  - title: "Affinity Photo 2 · 清晰度"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_clarity.html"
  - title: "Affinity Photo 2 · 高通"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_highPass.html"
  - title: "Affinity Photo 2 · 钝化蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_unsharpMask.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 清晰度、钝化蒙版与高通锐化

选择局部对比、带阈值的边缘锐化或中性灰细节图层。

1. 在图层面板打开 **实时滤镜**。用 **清晰度 > 力度** 调整局部对比。在 100% 缩放下判断锐化细节，避免显示缩放平均掉边缘变化。

2. 在 **钝化蒙版** 中，小 **半径** 针对细节，**因数** 控制增加的对比。提高 **阈值** 可让低对比颗粒低于锐化门槛。

![清晰度、钝化蒙版与高通锐化 · 清晰度 · 钝化蒙版 · 高通](./assets/controls.svg)

3. 使用 **高通** 时，先用 **⌘J**（**Ctrl+J**）复制像素图层。在副本内嵌套实时滤镜，启用 **单色**，增大半径直到所需边缘从灰底显现。

4. 将副本设为 **柔光** 或 **覆盖**，使中性灰不改变底图。降低副本不透明度可减弱对比，减小半径可收窄光晕。
