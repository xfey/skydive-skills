---
name: illustrator-blend-spine
title: "用替换混合轴制作渐变节奏带"
description: "让十根色条沿曲线改变长短和颜色，再切换朝向和排列方向。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [混合工具, 替换混合轴, 指定步数, 对齐路径]
sources:
  - title: "创建混合"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/create-object-blends.html"
  - title: "混合选项概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/blend-options-overview.html"
  - title: "修改混合对象的混合轴"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/modify-spine-of-blended-objects.html"
---

# 用替换混合轴制作渐变节奏带

两端各一根色条，加上八个中间对象正好十根。用开放曲线把首尾分开。

1. 左侧放青色短条，右侧放橙色长条。用**混合工具（W）**依次点两个左上角，配对对应锚点。
2. 选中混合对象，双击**混合工具**。将**间距 > 指定步数**设为 **8**。若路径变长时要保持间距，改用**指定距离**。

![数清中间对象，两端的原始色条，8 步加 2 个端点，共 10 根](./assets/setup.svg)

3. 用**钢笔工具（P）**画一条开放弧线。连同混合对象一起选中，执行 `对象 > 混合 > 替换混合轴`。
4. 再双击**混合工具**，选**对齐路径**让色条垂直于弧线，形成扇面。选**对齐页面**则保持直立。
5. 若长条跑到左端，选 `对象 > 混合 > 反转混合轴`。用**直接选择工具（A）**拖混合轴手柄调弧度。

![同一条混合轴上的方向，对齐页面，对齐路径](./assets/result.svg)
