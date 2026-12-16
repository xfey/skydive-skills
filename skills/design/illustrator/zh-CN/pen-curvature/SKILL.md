---
name: illustrator-pen-curvature
title: "钢笔与曲率工具：贝塞尔切线与手柄拆分"
description: "钢笔工具直接控制贝塞尔手柄，曲率工具按点位生成平滑曲线，并可切换平滑点与角点。"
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

# 钢笔与曲率工具：贝塞尔切线与手柄拆分

手柄方向决定锚点处的切线，长度决定曲线沿该方向延伸多远才转弯。

1. **放置锚点**　用**钢笔工具**（**P**）单击建立角点，拖动建立平滑点。按住 **Shift** 将方向限制在 45° 的整数倍。在曲线最高点或最低点水平拖动。
2. **控制弧度**　手柄长度可先取相邻锚点间距的三分之一。用**直接选择工具**（**A**）移动锚点或拉长手柄。用 **P** 单击起点闭合路径。

![钢笔工具的切线方向与路径闭合 · 极值点处的水平切线 · 单击起点闭合路径](./assets/setup.svg)

3. **拆分切线**　用 **P** 绘制时按住 **Option**（Windows **Alt**）单独拖出射手柄，入射曲线保留原方向。
4. **转换已有连接点**　用**锚点工具**（**Shift+C**）单击平滑点收回两侧手柄。从锚点拖出共线手柄，单独拖动其中一个即可解除共线关系。
5. **用曲率工具插值**　按 **Shift + 反引号**切换到**曲率工具**。单击放置平滑点，双击建立角点或切换已有点的类型，按 **Esc** 结束开放路径。

![连接处的手柄方向 · 平滑点共用一条切线 · 角点两侧手柄各自转向](./assets/result.svg)
