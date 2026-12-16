---
name: blender-cryptomatte-selective-grade
title: "Cryptomatte 通道、ID 拾取与蒙版调色"
description: "合并多个物体或材质 ID，将边缘覆盖率接入合成节点的系数。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["Cryptomatte", "合成器", "渲染通道", "蒙版", "局部调色"]
sources:
  - title: "Blender 4.5 · 通道"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · Cryptomatte 节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/compositing/types/mask/cryptomatte.html"
  - title: "Blender 5.0 · 简介"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/introduction.html"
  - title: "Blender 5.0 · 组输出"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/types/output/group_output.html"
  - title: "Blender 5.0 · 色相/饱和度/明度节点"
    url: "https://docs.blender.org/manual/zh-hans/5.0/compositing/types/color/adjust/hue_saturation.html"
---

# Cryptomatte 通道、ID 拾取与蒙版调色

共用材质时物体 ID 仍能区分几何，材质 ID 则能跨物体选取同类表面。

- 在`视图层属性 → 通道 → Cryptomatte`勾选 **物体**，按 **F12** 渲染。要按表面材质区分，就在渲染前改选 **材质**。

- 在合成器中，4.5 勾选 **使用节点**，5.0 点 **新建**。按 **Shift+A** 加 **Cryptomatte**，源选 **渲染**，指定以 **CryptoObject** 结尾的渲染层（材质通道选 **CryptoMaterial**）。

- 连接 **选取 → 预览器** 并启用 **背景图**。在 Cryptomatte 点 **+** 逐个取样，用 **−** 移除误选 ID。当前节点会直接读取通道。

![拾取 ID · 选取 · 三个 ID · 蒙版 · 选中两个](./assets/setup-matte.svg)

- 把 **渲染层 · 图像** 接入 **色相/饱和度/明度 · 图像**，**蒙版** 接系数。设 **饱和度 0.65**。白区完整应用，灰色保留边缘的部分覆盖。

- 结果接 **预览器**。4.5 还要接 **合成**，5.0 则接活动 **组输出** 的第一个图像输入作为最终输出。

- 5.0 在`输出属性 → 后期处理 → 管线`启用 **合成处理**。取不到 ID 时，确认场景和视图层正确，并在启用通道后重新渲染。

![局部饱和度 · 色相节点 · 系数 · 色相节点 · 图像 · 最终输出](./assets/result-net.svg)
