---
name: photoshop-vanishing-point-wrap
title: "消失点的透视平面、网格与浮动选区"
description: "创建关联平面，根据网格颜色判断透视，在平面间变换粘贴的像素。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [消失点, 透视, 海报, 样机]
sources:
  - title: "消失点平面定义参考 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/define-perspective-planes-in-vanishing-point.html"
  - title: "桌面版 Photoshop 中的消失点 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/artistic-stylize-filters/vanishing-point-in-photoshop.html"
  - title: "How to combine layers in Perspective using Photoshop with Vanishing Point. - PhotoshopCAFE"
    url: "https://photoshopcafe.com/combine-layers-perspective-using-photoshop-vanishing-point/"
---

# 消失点的透视平面、网格与浮动选区

网格定义投影关系。浮动选区会随所在平面改变透视，也能跨越相连平面。

1. 选中源像素，按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**） **合并拷贝**。在目标文档新建空白像素层，按 **Cmd+D**（Windows **Ctrl+D**）取消选区。
2. 选 `滤镜 > 消失点`，或按 **Cmd+F**（Windows **Ctrl+F**）搜索 `消失点`。用 **创建平面工具（C）** 依次点四角，以较长的直边校准网格。
3. 用 **编辑平面工具（V）** 调整节点。红色表示平面无效，黄色提示角度异常，蓝色表示网格有效。按住 **Cmd**（Windows **Ctrl**）拖动边中点拉出垂直平面，再调 **角度**。

![关联平面，基础平面，从边缘扩展，跨面投影](./assets/diagram.svg)

4. 在滤镜内按 **Cmd+V**（Windows **Ctrl+V**），把浮动选区拖入平面，跨共用边移动。取消选择前可用 **变换工具** 缩放或旋转。
5. 点 **确定** 渲染到当前图层。重新打开滤镜可继续使用网格，已提交的像素不再是浮动选区。

![网格提示，红色，黄色，蓝色](./assets/settings.svg)
