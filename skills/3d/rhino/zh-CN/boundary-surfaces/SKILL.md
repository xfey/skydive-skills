---
name: rhino-boundary-surfaces
title: "边界建面与轮廓旋转成形"
description: "根据平面边界、空间边缘或旋转轴选择建面方法。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["PlanarSrf", "EdgeSrf", "Revolve", "RailRevolve", "平面曲线", "边缘曲线"]
sources:
  - title: "McNeel · Rhino 8 · PlanarSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/planarsrf.htm"
  - title: "McNeel · Rhino 8 · EdgeSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/edgesrf.htm"
  - title: "McNeel · Rhino 8 · Revolve"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/revolve.htm"
  - title: "McNeel · Rhino 8 · RailRevolve"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/railrevolve.htm"
---

# 边界建面与轮廓旋转成形

**曲面**菜单可按完整周界建面，也可用一条轮廓绕轴生成曲面。

- **平面曲线** `_PlanarSrf` 使用共面的封闭环。完全内含的环成为孔，部分重叠的环各自建面。

- **边缘曲线** `_EdgeSrf` 使用两至四条曲线。三边围合时奇点在首选边对面，四边则提供自然的四边 UV 结构。

![边界建面与轮廓旋转成形 · 平面曲线 / 边缘曲线 / 旋转成形](./assets/controls.svg)

- **旋转成形** `_Revolve` 先选轮廓，再用两点定轴。选 **360度** 或设置起始角与旋转角，输出曲面或细分物件。

- **沿着路径旋转** `_RailRevolve` 依次选轮廓、路径和轴。路径控制径向比例。路径高度变化时可用**缩放高度**以轴起点为基准做轴向缩放。
