---
name: affinity-designer-pressure-profile
title: "笔画压力曲线与轮廓保存"
description: "在压力图表中设计渐细笔画，并在其他路径上复用轮廓。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["等宽", "单端渐细", "双端渐细", "压力", "保存轮廓"]
sources:
  - title: "Affinity Designer 2 · 压力敏感度"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/pressure.html"
  - title: "Affinity Designer 2 · 编辑页面上的压力配置文件"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/edit_pressureProfiles.html"
  - title: "Affinity Designer 2 · 笔画面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/strokePanel.html"
---

# 笔画压力曲线与轮廓保存

在压力图表中设计渐细笔画，并在其他路径上复用轮廓。

1. 选中曲线，打开**窗口 > 笔画**，设定**宽度**后单击**压力**。横轴从路径起点延伸至终点，控制点越高，对应位置压力越大。

2. 上下拖动未选中的端点可同时移动两端。单击一个端点将其单独选中，再向下移近零值，形成单端渐细。

![笔画压力曲线与轮廓保存 · 等宽 · 单端渐细 · 双端渐细](./assets/controls.svg)

3. 单击图表添加控制点。压低两端、抬高中间形成双端渐细。水平移动峰值可改变最宽位置。选中新增点并按 **Delete**（**Del**）即可移除。

4. 选择**保存轮廓**，在另一笔画上单击保存的缩略图。图表与**笔画宽度工具 (W)** 共享压力点。画笔的**大小变化**和**不透明度变化**决定纹理响应。
