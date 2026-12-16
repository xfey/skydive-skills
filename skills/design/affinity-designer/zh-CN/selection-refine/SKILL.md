---
name: affinity-designer-selection-refine
title: "选取画笔与边缘优化"
description: "分离像素区域，控制边缘柔和度并输出蒙版。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["选取画笔", "优化边缘", "蒙版", "遮罩"]
sources:
  - title: "Affinity Designer 2 · 选取画笔工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_selectionBrush.html"
  - title: "Affinity Designer 2 · 优化像素选取项边缘"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Selections/selections_refine.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 选取画笔与边缘优化

分离像素区域，控制边缘柔和度并输出蒙版。

1. 在**像素角色**用**选取画笔工具 (W)** 处理像素图层。选择**添加**或**扣减**，在狭窄处减小**宽度**。**所有图层**可把其他图层纳入选取计算。

2. 开启**吸附到边缘**使选区扩展至边界。单击**优化**或选择**选择 > 优化边缘**。图像轮廓保留**遮罩边缘**，直边则可关闭。

![选取画笔与边缘优化 · 选取画笔 · 优化边缘 · 蒙版](./assets/controls.svg)

3. 调节**边界宽度**，用**调整画笔 > 遮罩**刷过不确定区域。用**前景**或**背景**标出确定区域。**平滑化**简化轮廓，**羽化**柔化透明度过渡。

4. 用**坡度**向内或向外移动半透明边缘。将**输出**设为**蒙版**以作用于当前目标，或选**新建包含蒙版的图层**生成独立结果，再单击**应用**。
