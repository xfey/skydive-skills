---
name: blender-compositor-glare
title: "合成器眩光的阈值、范围与独立输出"
description: "分开控制高亮提取与眩光强度，区分辉光、雾晕和条斑。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["眩光", "辉光", "雾晕", "条斑"]
sources:
  - title: "Blender 4.5 · 眩光节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/filter/glare.html"
  - title: "Blender 5.0 · 眩光节点"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/types/filter/glare.html"
  - title: "Blender 5.0 · 组输出"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/types/output/group_output.html"
---

# 合成器眩光的阈值、范围与独立输出

节点先从输入图像提取高亮，再生成眩光。仅改变显示曝光不会改动输入值。

- 按 **F12** 渲染。合成器在 4.5 开启 **使用节点**，5.0 点 **新建**。按 **Shift+A** 添加 **眩光**，接入 **渲染层 → 图像**。

- 将 **高亮** 接 **预览器**。场景线性图像可从 **阈值 1** 起调，提高阈值只保留更亮区域，增加 **平滑度** 柔化过渡。

- **辉光** 计算较快，**雾晕** 光晕更柔和。用 **尺寸** 调整范围，**强度** 调亮度。**条斑** 用数量和角度控制放射方向。

![高亮提取与扩散](./assets/controls.svg)

- **图像** 包含原图与眩光，**眩光** 仅输出效果。要单独染色时用后者，再与原图相加一次。

- **质量 → 高** 使用完整分辨率。合并图像在 4.5 接 **合成**，5.0 接活动 **组输出**。
