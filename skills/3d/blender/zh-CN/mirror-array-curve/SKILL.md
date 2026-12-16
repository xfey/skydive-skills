---
name: blender-mirror-array-curve
title: "用镜像、阵列和曲线铺设弯道踏板"
description: "统一原点与形变轴，用半块踏板驱动整条弯曲栈道。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["镜像", "阵列", "曲线", "适配曲线", "修改器"]
sources:
  - title: "Blender 4.5 · 镜像修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/mirror.html"
  - title: "Blender 4.5 · 阵列修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/array.html"
  - title: "Blender 4.5 · 曲线修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/deform/curve.html"
---

# 用镜像、阵列和曲线铺设弯道踏板

沿局部 +X 排列单元，先沿 Y 镜像补齐宽度，再顺路径复制。

1. 让网格和贝塞尔曲线的原点重合，按 **Ctrl+A** 对两者应用旋转与缩放。曲线首点放在共同原点，切线朝 +X。
2. 编辑模式下让半块踏板占据 **X = 0…0.30 m**，中缝开口放在 **Y = 0**。`添加修改器 → 镜像`只开 **Y**，勾选 **合并** 与 **范围限制**。
3. 第二个修改器选 **阵列**，**相对偏移** 设 **(1.05, 0, 0)**，留 15 毫米缝。**适配类型 → 适配曲线** 选择路径。

![局部轴向 · 镜像 / Y · 阵列 / X × 1.05 · 曲线 / +X](./assets/setup-stack.svg)

4. 最后添加 **曲线**，指定同一路径，**形变轴** 选正 **X**。适配曲线负责数量，最后的修改器负责弯曲。
5. 长踏板在急弯处跨成直线时，用 **Ctrl+R** 给源网格横切两三刀，增加参与形变的顶点行。
6. 整体侧偏时检查原点与局部 Y 位置。路径翻转时，进入曲线编辑模式选中控制点，按 **Option+T**（Windows **Alt+T**）清空倾斜量。

![重复单元 · 直线阵列 · 沿路径形变](./assets/result-bend.svg)
