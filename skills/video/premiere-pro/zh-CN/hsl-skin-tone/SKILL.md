---
name: premiere-pro-hsl-skin-tone
title: "Lumetri HSL 辅助：选色范围、蒙版优化与局部校正"
description: "用 HSL 范围手柄、选区预览和 YUV 矢量示波器隔离并校正颜色。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["肤色", "HSL 辅助", "矢量示波器", "Lumetri", "蒙版"]
sources:
  - title: "在 Premiere 中使用 HSL 辅助控件校正颜色 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/correct-color-using-hsl-secondary-controls.html"
  - title: "了解 Premiere 中的 Lumetri 示波器 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
  - title: "在 Premiere 中创建和编辑多个 Lumetri Color 效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "Pro Tips for Stunning Color Grading — Premiere Gal"
    url: "https://premieregal.com/blog/2024/5/21/pro-tips-for-stunning-color-grading"
---

# Lumetri HSL 辅助：选色范围、蒙版优化与局部校正

色相、饱和度和亮度共同决定选区。矢量示波器上，角度代表色相，离中心的距离代表饱和度。

1. 在**窗口 > Lumetri 颜色 > HSL 辅助 > 键**中用**设置颜色**吸管取样，加号和减号吸管分别补选与排除样本。

2. 选**白色/黑色**，白色表示选中。拖动 H、S、L 上方三角形限定范围，下方三角形柔化过渡，中间区域平移整个范围。

![色相角与肤色线的相对位置](./assets/vectorscope.svg)

3. 在**优化**中提高**降噪**消除散点，用**模糊**柔化边缘。其他区域颜色相同时，给这一 Lumetri 实例加蒙版限制空间范围。

4. 切到**颜色/黑色**，在**窗口 > Lumetri 示波器**内右键选**矢量示波器 YUV**。处理肤色时可参照红黄之间的肤色线判断色团角度。

5. 关闭预览，在**校正**中改变选区内的色相或饱和度。若运动时选区闪烁，先放宽过渡范围再增加模糊。

![局部校正肤色](./assets/before-after.png)
