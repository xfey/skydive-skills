---
name: blender-mirror-array-curve
title: "镜像、阵列与曲线修改器的原点和形变轴配合"
description: "对齐局部轴，以镜像后的包围盒计算阵列间距，再沿样条线形变。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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
  - title: "Blender 5.0 · 阵列修改器"
    url: "https://docs.blender.org/manual/zh-hans/5.0/modeling/modifiers/generate/array.html"
  - title: "Blender 5.0 · 阵列 (旧版) 修改器"
    url: "https://docs.blender.org/manual/zh-hans/5.0/modeling/modifiers/generate/array_legacy.html"
---

# 镜像、阵列与曲线修改器的原点和形变轴配合

4.5 按镜像、阵列、曲线的顺序求值。5.0 用 **阵列 (旧版)** 复现适配曲线设置，新阵列另有曲线形状。

- 让网格和贝塞尔曲线的原点重合，按 **Ctrl+A** 对两者应用旋转与缩放。曲线首点放在共同原点，切线朝 +X。

- 在`修改器 → 添加修改器 → 镜像`开启 **Y**，局部 Y = 0 为接缝。**合并** 焊接阈值内的点，**范围限制** 在编辑时约束到达镜面的顶点。

- 再加 **阵列**。**相对偏移 X = 1.05** 留出求值后 X 向宽度 **5%** 的间隙。固定步距只用 **恒定偏移**。在 **适配类型 → 适配曲线** 指定路径。

![局部轴向 · 镜像 / Y · 阵列 / X × 1.05 · 曲线 / +X](./assets/setup-stack.svg)

- 最后添加 **曲线**，指定同一路径，**形变轴** 选正 **X**。适配曲线负责数量，最后的修改器负责弯曲。

- 形变只移动现有顶点。急弯出现直线段时，在编辑模式按 **Ctrl+R** 添加横向环线。

- 整体侧偏时检查原点与局部 Y 位置。路径翻转时，进入曲线编辑模式选中控制点，按 **Option+T**（Windows **Alt+T**）清空倾斜量。

![重复单元 · 直线阵列 · 沿路径形变](./assets/result-bend.svg)
