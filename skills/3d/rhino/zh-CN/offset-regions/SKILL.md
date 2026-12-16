---
name: rhino-offset-regions
title: "偏移转角与曲线布尔区域"
description: "设置偏移转角，从重叠曲线提取封闭边界。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Offset", "CurveBoolean", "圆角", "选择区域", "结合区域"]
sources:
  - title: "McNeel · Rhino 8 · Offset"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/offset.htm"
  - title: "McNeel · Rhino 8 · CurveBoolean"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/curveboolean.htm"
---

# 偏移转角与曲线布尔区域

**曲线 → 偏移曲线** `_Offset` 先设距离再点选侧向，也可用**通过点**定位。

- **两侧**生成成对轮廓。开放曲线可用**加盖**的平头或圆头连接端部。**松弛**移动编辑点，偏移距离可有变化。

- 外角可选**尖锐、圆角、平滑、斜角、无**。内侧偏移距离超过局部曲率半径时可能出现回环。

![偏移转角与曲线布尔区域 · 圆角 / 选择区域 / 结合区域](./assets/controls.svg)

- 运行**曲线布尔运算** `_CurveBoolean`，选相交曲线后按 Enter。点选要保留的区域，再点取消。**结合区域**去掉相邻选区之间的分界。

- **输出为**可选曲线或曲面。**删除输入物件**可选无、全部或使用的，选无可保留原线继续组合其他区域。
