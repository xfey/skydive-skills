---
name: illustrator-compound-logo
title: "用形状生成器拼云朵，给标志留一个可调的孔"
description: "用形状生成器合并云瓣，再用路径查找器保留可以移动的镂空形状。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [形状生成器, 路径查找器, 复合形状, 标志设计]
sources:
  - title: "使用形状生成器工具创建形状"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/create-shapes-using-the-shape-builder-tool.html"
  - title: "使用路径查找器创建复合形状"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/create-compound-shapes-with-pathfinder.html"
  - title: "路径查找器面板概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/pathfinder-panel-overview.html"
  - title: "Design a Modern Gradient Logo Using Adobe Illustrator’s Shape Builder Tool"
    url: "https://blog.spoongraphics.co.uk/tutorials/videos/design-a-modern-gradient-logo-using-adobe-illustrators-shape-builder-tool"
---

# 用形状生成器拼云朵，给标志留一个可调的孔

先把外轮廓拼成一条路径。内部的圆孔单独处理，方便之后调整孔径和位置。

1. 让三个圆与底部圆角矩形相交。全选这四个对象，按 **Shift+M** 切换到**形状生成器工具**，从要保留填色的区域起拖。
2. 拖过每条内部接缝，包括狭窄的月牙区。按住 **Option**（Windows **Alt**）单击伸出轮廓的碎片将其删除。

![合并云朵外轮廓，三个圆叠在底座上，拖过所有交叠区](./assets/setup.svg)

3. 把小圆放在云朵内部，置于云朵上层，同时选中两者，打开 `窗口 > 路径查找器`。
4. 在**形状模式**下按住 **Option**（Windows **Alt**）点**减去顶层**，生成复合形状。直接单击会把相减结果固定下来。
5. 在 `窗口 > 图层` 展开复合形状，单选小圆调整位置。需要固定轮廓时，在交付副本上点路径查找器的**扩展**。

![保留可编辑的圆孔，顶层圆形挖空云朵，在复合形状内移动圆孔](./assets/result.svg)
