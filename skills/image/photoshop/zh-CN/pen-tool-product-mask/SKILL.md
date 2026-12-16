---
name: photoshop-pen-tool-product-mask
title: "钢笔工具的贝塞尔手柄、复合路径与矢量蒙版"
description: "用闭合路径合并轮廓、减去内孔，通过锚点编辑矢量蒙版。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [钢笔工具, 产品抠图, 矢量蒙版, 路径操作]
sources:
  - title: "在 Photoshop 中使用钢笔工具绘制路径 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/draw-shapes-paths/draw-lines-curves/draw-paths-with-the-pen-tool.html"
  - title: "在桌面版 Adobe Photoshop 中使用矢量蒙版为图层添加遮罩 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/mask-layers-with-vector-masks.html"
  - title: "钢笔工具，用钢笔工具抠出大长腿实例 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2015/138056.html"
---

# 钢笔工具的贝塞尔手柄、复合路径与矢量蒙版

**路径** 模式在路径面板中建立轮廓，**形状** 模式生成可填充、可描边的图层。要用路径裁出已有图层的轮廓，可建立矢量蒙版。

1. 选 **钢笔工具（P）**，模式设为 **路径**，选 **路径操作 > 合并形状**。在角上单击，在弧线最外侧沿切线方向拖动。
2. 遇到转角，按住 **Option**（Windows **Alt**）单独拖动出端手柄。点起点闭合，在 `窗口 > 路径` 中双击 **工作路径** 命名。
3. 选中已存路径，选 **减去顶层形状**，在外轮廓内再画一条闭合路径。**与形状区域相交** 只保留重叠部分。

![复合路径，外轮廓，减去内孔，矢量蒙版](./assets/diagram.svg)

4. 选中目标图层和已存路径，执行 `图层 > 矢量蒙版 > 当前路径`。用 **路径选择工具（A）** 移动整条子路径。
5. 用 **直接选择工具（A）** 编辑单个锚点。手柄方向决定切线方向，长度控制曲线沿切线延伸的距离。**属性 > 羽化** 可柔化蒙版而不改变路径。

![锚点控制，平滑点，转角，直接选择工具](./assets/settings.svg)
