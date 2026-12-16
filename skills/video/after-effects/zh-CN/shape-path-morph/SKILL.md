---
name: after-effects-shape-path-morph
title: "形状路径：贝塞尔顶点对应与变形插值"
description: "用顶点顺序、路径方向和闭合路径的第一个顶点控制形状变形。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["形状变形", "贝塞尔路径", "第一个顶点", "插值"]
sources:
  - title: "管理形状路径和蒙版并对其进行动画制作"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
  - title: "形状图层的绘画和路径操作、形状属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# 形状路径：贝塞尔顶点对应与变形插值

形状插值按顺序配对顶点。保持点数一致并统一路径方向可减少关键帧之间的扭转。

1. 在 **内容** 中按住 **Control** 单击参数化形状路径（Windows **右击**），选 **转换为贝塞尔曲线路径**。**钢笔工具（G）** 绘制的路径可直接编辑顶点。

2. 对闭合路径，用 **选择工具（V）** 分别选中对应顶点，执行 `图层 > 蒙版和形状路径 > 设置第一个顶点`。较大的方块表示起点。

![四组对应顶点、圆、中间帧、菱形](./assets/diagram.svg)

3. 开启 **路径** 秒表。移到另一时间，拖动顶点和方向手柄，或复制另一条路径的 **路径** 属性值并粘到动画属性上。

4. 在钢笔工具组中选 **转换顶点工具**。单击平滑点收回手柄，从角点拖出手柄可恢复曲线。按住 **Shift** 单击多个顶点可一起移动。

5. 拖到中间帧检查交叉。若起点或绕行方向不同，先修正源路径再粘贴。按 **U** 显示路径关键帧，选中后按 **F9** 调整缓动。
