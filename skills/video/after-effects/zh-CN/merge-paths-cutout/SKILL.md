---
name: after-effects-merge-paths-cutout
title: "合并路径：布尔模式与运算顺序"
description: "用相加、相减、相交或排除交集组合路径，再为运算结果添加填充和描边。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["合并路径", "相减", "布尔运算", "形状组"]
sources:
  - title: "形状图层的绘画和路径操作、形状属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# 合并路径：布尔模式与运算顺序

合并路径读取同组内位于它上方的路径。相减时，路径的上下顺序决定保留区域。

1. 选 `图层 > 新建 > 形状图层`，在 **内容** 选 **添加 > 组**。在组内同一级放置两条以上闭合路径。

2. 选 **添加 > 合并路径**。让运算排在输入路径下方，共用的 **填充** 或 **描边** 再放到运算下方。移除遮挡结果的独立样式。

![上层路径减下层路径、两条路径、相减、下层路径偏移](./assets/diagram.svg)

3. **合并** 生成复合路径，**相加** 保留并集，**相交** 仅保留公共区域。两条路径使用 **排除交集** 时会挖去重合部分。

4. **相减** 从最上方路径扣除下方路径覆盖的区域。在时间轴互换路径上下顺序可改变被扣除的一侧。

5. 给单条路径的 **位置** 或 **路径** 打关键帧可改变相交范围。调外层组的 **变换** 可移动整个运算结果。
