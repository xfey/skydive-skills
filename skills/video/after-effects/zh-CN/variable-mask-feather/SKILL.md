---
name: after-effects-variable-mask-feather
title: "蒙版路径：关键帧变换与可变宽度羽化"
description: "变换闭合蒙版并微调顶点，用羽化手柄分别控制各段边缘的过渡宽度。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["蒙版羽化工具", "动态遮罩", "蒙版路径", "可变羽化"]
sources:
  - title: "在 After Effects 中使用 Alpha 通道、蒙版和遮罩"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-transparency-and-compositing/work-with-alpha-channels-and-masks/alpha-channels-masks-mattes.html"
  - title: "管理形状路径和蒙版并对其进行动画制作"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
  - title: "School of Motion • How to Use Masks in After Effects"
    url: "https://schoolofmotion.com/blog/how-to-use-masks-in-after-effects"
---

# 蒙版路径：关键帧变换与可变宽度羽化

**蒙版羽化（F）** 统一调整整条轮廓。闭合蒙版上的可变羽化手柄可分别指定内外侧过渡边界。

1. 挑轮廓清楚的一帧。用 **钢笔工具（G）** 在素材层画闭合蒙版，沿虚边中线走。只在稳定的特征处布点。

2. 按 **M**，打开 **蒙版路径** 秒表。在动作转向帧用 **选择工具（V）** 双击顶点，先整体变换路径。按 **Return**（Windows **Enter**）后再调单点。

![羽化手柄、窄羽化、均匀羽化、可变羽化](./assets/diagram.svg)

3. 检查相邻关键帧之间的偏移，修正时保持顶点顺序。在 `图层 > 蒙版 > 羽化衰减` 选 **平滑** 让过渡两端变缓，或选 **线性** 使透明度均匀变化。

4. 长按钢笔图标选 **蒙版羽化工具**。从虚边向外拖出长手柄，在锐边两侧放置短手柄限制扩散。1080p 下锐边可试 **1–2 像素**，虚边可试 **8–20 像素**。

5. 使用羽化工具时，按 **左右方向键** 沿路径移动羽化点，按 **上下方向键** 调节宽度。按住 **Option**（Windows **Alt**）拖动手柄可调节张力。羽化点随 **蒙版路径** 一起设置关键帧。
