---
name: premiere-pro-lumetri-rgb-curves
title: "Lumetri RGB 曲线：主曲线对比度与通道平衡"
description: "读取输入输出电平，绘制 S 曲线并按明暗范围调整单独通道。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Lumetri 颜色", "RGB 曲线", "对比度", "通道平衡"]
sources:
  - title: "在 Premiere Pro 中使用 RGB 曲线调整颜色"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/correct-color-using-rgb-curves.html"
  - title: "在 Premiere 中调整基本颜色校正"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/basic-color-correction-options.html"
---

# Lumetri RGB 曲线：主曲线对比度与通道平衡

横轴为输入，纵轴为输出。初始对角线表示各数值原样输出。

1. 选中剪辑，打开**窗口 > Lumetri 颜色 > 曲线 > RGB 曲线**。选择白色主曲线同时调整三个通道。

2. 单击对角线加点。左下对应阴影，右上对应高光。上拖提亮、下拖压暗对应的输入范围。

3. 下拉阴影点、上提高光点得到 S 曲线。斜率增大处局部对比度提高，平坦处明暗差异被压缩。

![输入电平与输出电平的映射](./assets/controls.svg)

4. 选红、绿或蓝通道。上提增加该色，下压分别偏向青、洋红或黄。可在相邻明暗位置加点限制影响范围。

5. 按住 **Cmd**（Windows **Ctrl**）单击控制点删除。打开**窗口 > Lumetri 示波器**，右键选**分量显示（RGB）** 查看通道截断和中性对齐。
