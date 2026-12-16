---
name: affinity-photo-refine-selection
title: "优化边缘的画笔与输出模式"
description: "分离边界混合像素，控制过渡，并决定输出选取项、蒙版还是新图层。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["优化边缘", "羽化", "蒙版", "前景", "遮罩", "背景"]
sources:
  - title: "Affinity Photo 2 · 优化像素选取项边缘"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Selections/selections_refine.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 优化边缘的画笔与输出模式

分离边界混合像素，控制过渡，并决定输出选取项、蒙版还是新图层。

1. 用 **⌘⌥R**（**Ctrl+Alt+R**）打开 **选择 > 优化边缘**。用 **黑白** 查看 Alpha，增大 **边界宽度** 可扩大沿选区分析的带状区域。

2. 用 **遮罩** 跨过不确定边缘的两侧涂刷。**前景** 强制纳入，**背景** 强制排除，**羽化** 局部柔化。用 **[** 和 **]** 调整笔尖。

![优化边缘的画笔与输出模式 · 前景 · 遮罩 · 背景](./assets/controls.svg)

3. **平滑化** 修整轮廓，**羽化** 扩大不透明度过渡，**坡度** 移动半透明边界。直边无需跟随附近纹理时，关闭 **遮罩边缘**。

4. **输出** 选 **选取项** 可继续编辑，选 **蒙版** 可反复调整遮挡。**新建图层** 和 **新建包含蒙版的图层** 会处理合成边缘的杂色，后者还保留可编辑蒙版。
