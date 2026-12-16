---
name: premiere-pro-hsl-skin-tone
title: "用 HSL 辅助选肤色并用矢量示波器校偏色"
description: "从脸颊取色，清理选区并隔离同色墙面，局部修正肤色偏绿。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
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

# 用 HSL 辅助选肤色并用矢量示波器校偏色

先平衡曝光。人脸受绿色反光影响时，用肤色线参考色相，点云离圆心的距离表示饱和度。

1. 从 Lumetri 实例菜单选**添加 Lumetri 颜色效果**。展开 **HSL 辅助 > 键 > 设置颜色**，在脸颊中间调取样，避开嘴唇和反光。
2. 启用**白色/黑色**预览。用加号吸管补选暗侧脸颊和额头。先收窄 **H**，再用 **S** 排除低饱和墙面，用 **L** 排除强反光。

![脸颊取样与矢量示波器](./assets/vectorscope.svg)

3. 在**优化**中试**降噪 8、模糊 3**。若木墙仍呈白色，给这层 Lumetri 添加宽松的羽化蒙版，仅覆盖人脸。
4. 换到**颜色/黑色**，在**窗口 > Lumetri 示波器**中启用**矢量示波器 YUV**。观察脸颊色团与红黄之间肤色线的位置，再关闭选区预览。
5. 在**校正**中把**色调**略推向洋红。开关该效果，对比转头时的下颌。若颜色闪动，拉宽 HSL 选区的柔和过渡。

![局部校正肤色](./assets/before-after.png)
