---
name: illustrator-pen-curvature
title: "用钢笔和曲率工具画出圆肩尖叶"
description: "在最宽处控制贝塞尔曲线的切线，在叶尖拆分手柄，让两段弧线转折分明。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [钢笔工具, 曲率工具, 贝塞尔曲线, 锚点, 方向手柄]
sources:
  - title: "用钢笔工具绘制曲线"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/draw-shapes-and-paths/draw-shapes/draw-curves-with-the-pen-tool.html"
  - title: "使用曲率工具绘制形状"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/draw-shapes-and-paths/draw-shapes/draw-shapes-with-the-curvature-tool.html"
  - title: "转换路径上的锚点"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/draw-shapes-and-paths/modify-paths/convert-anchor-points-on-a-path.html"
---

# 用钢笔和曲率工具画出圆肩尖叶

用四个锚点画一片叶子。上下两个平滑点控制饱满度，左右两个角点收尖。

1. 用**钢笔工具（P）**单击左尖。在最高处按住 **Shift** 水平向右拖，手柄长度先取到叶尖距离的三分之一。
2. 单击右尖，在最低处按住 **Shift** 向左拖，再点起点闭合。上下两处的切线都保持水平。

![四个锚点确定轮廓，最高点的水平切线，回到左尖闭合](./assets/setup.svg)

3. 用**直接选择工具（A）**把上方锚点往外移。要让叶肩更平缓，拉长手柄即可。
4. 用**锚点工具（Shift+C）**在叶尖拖出手柄，再按住 **Option**（Windows **Alt**）单独拖动一侧手柄，让两条弧线以不同角度进入叶尖。
5. 改用**曲率工具**时，双击锚点切换角点和平滑点，拖动平滑点调整弧度。按 **Esc** 结束。

![连接处的手柄方向，平滑点共用一条切线，叶尖两侧手柄各自转向](./assets/result.svg)
