---
name: after-effects-radial-trim-paths
title: "用修剪路径和中继器制作放射线动效"
description: "错开开放路径两端的修剪动画，再绕同一中心旋转复制出十二道向外迸发的短线。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [形状图层, 修剪路径, 中继器, 放射线, 描边, MG动画]
sources:
  - title: "形状图层的绘画和路径操作、形状属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# 用修剪路径和中继器制作放射线动效

让线尾比线头晚动 4 帧，线段就会先伸长，再向外移动并消失。

1. 选 `图层 > 新建 > 形状图层`，选中空图层。用 **钢笔工具（G）**，设 **填充** 为 **无**、**描边 8 px**。在图层锚点正上方留一点间隙单击，再按住 **Shift** 向上单击，画一条开放的竖线。
2. 展开 **内容**，选中形状组，点 **添加 > 修剪路径**。保持 **偏移 0°**，把 **结束** 从第 0 帧的 **0%** 动画到第 8 帧的 **100%**，把 **开始** 从第 4 帧的 **0%** 动画到第 12 帧的 **100%**。使用线性关键帧。

![错开开始与结束，半段长的短线沿路径向外移动](./assets/trim.svg)

3. 选中 **内容**，点 **添加 > 中继器**。将 **中继器 1** 拖到整个形状组下方，与组同级，让它复制已经修剪的描边。
4. 设 **副本 12**，展开 **变换: 中继器 1**，把 **锚点** 和 **位置** 都设为 **0, 0**，**旋转** 设为 **30°**（360° ÷ 12）。位置不归零，每个副本还会多偏移一段距离。
5. 要扩大中心空隙，把路径的两个顶点一起向外移。用图层的 **位置（P）** 移动整组放射线。

![形状组在中继器上方，十二条短线每隔三十度分布](./assets/repeater.svg)
