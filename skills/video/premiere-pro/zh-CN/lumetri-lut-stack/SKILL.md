---
name: premiere-pro-lumetri-lut-stack
title: "Lumetri LUT：输入转换、创意外观与 .cube 导出"
description: "按处理顺序安放技术与创意 LUT，导出可复用的颜色变换。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["LUT", "Lumetri 颜色", "创意外观", ".cube"]
sources:
  - title: "在 Premiere 中添加查找表"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/add-look-up-tables.html"
  - title: "在 Premiere 中创建和编辑多个 Lumetri Color 效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "在 Premiere 中保存和导出查找表"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/save-or-export-look-up-tables.html"
---

# Lumetri LUT：输入转换、创意外观与 .cube 导出

LUT 将输入色映射为输出色。预期输入色域与传递函数决定其放置位置。

1. 选择剪辑，打开**窗口 > Lumetri 颜色 > 基本校正 > 输入 LUT > 浏览**。仅当进入该效果的信号符合预期输入时才使用相应技术 LUT。

2. 序列色彩管理已完成源转换时，避免重复加载相同技术 LUT。应用面向显示空间的外观前先调曝光和白平衡。

3. 在**创意 > 外观**选择外观或浏览文件。**强度**为 0 时去除外观影响，100 为标称强度。

![Lumetri 内部处理顺序](./assets/controls.svg)

4. 从 **fx** 菜单选**添加 Lumetri 颜色效果**分开处理阶段。重命名实例，按 **Shift+5** 在**效果控件**拖效果标题，改变自上而下的处理顺序。

5. 选目标实例，从 Lumetri 面板菜单选**导出 .cube**。颜色表无法保存蒙版、晕影、跟踪或随时间变化的关键帧。
