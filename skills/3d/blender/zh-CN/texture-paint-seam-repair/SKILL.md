---
name: blender-texture-paint-seam-repair
title: "纹理绘制的图像槽、接缝出血与投射剔除"
description: "锁定画布和 UV 层，让笔触越过孤岛边界，同时保护被遮挡的表面。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["纹理绘制", "UV", "出血", "遮挡", "纹理槽"]
sources:
  - title: "Blender 4.5 · 纹理槽"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/texture_paint/tool_settings/texture_slots.html"
  - title: "Blender 4.5 · 选项"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/texture_paint/tool_settings/options.html"
---

# 纹理绘制的图像槽、接缝出血与投射剔除

薄壳接缝要给图像留出血，还要限制三维投射范围，分别处理远看漏色和背面串色。

- 在着色器编辑器找到接入基础色的 **图像纹理**，记下图像名与 UV 贴图，确认正反面没有重叠共用同一块 UV。

- 切换到 **纹理绘制**。在`工具设置 → 纹理槽`选 **单张图像**，指定该图与 **UV 贴图**，图像编辑器也显示同一文件。

- 在 **选项** 里，孤岛相隔至少 **12 像素** 时可先用 **出血 4 像素**。两侧出血之和要小于间隔，防止污染相邻岛。

![孤岛边缘 · 无出血 · 两侧各扩 4 像素](./assets/setup-bleed.svg)

- 开启 **遮挡** 和 **背面剔除**，视角正对接缝，在 3D 视图跨缝画一小笔，让两块孤岛同时着色。

- 转动视角，补画之前几乎侧对视线的区域。背面仍跟着变化时，先排查 UV 重叠。

- 新生成的图像用`图像 → 另存为`落盘。后续可在纹理槽点 **保存所有图像**，写入外部纹理或更新打包图像。

![笔触投射 · 穿过两层 · 仅正面受色](./assets/result-project.svg)
