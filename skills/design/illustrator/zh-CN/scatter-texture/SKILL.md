---
name: illustrator-scatter-texture
title: "散点画笔：随机范围、散布与旋转基准"
description: "散点画笔可沿描边分别调整大小、间距、垂直偏移与旋转角度。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [散点画笔, 随机, 间距, 旋转]
sources:
  - title: "创建画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "画笔面板概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "修改画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# 散点画笔：随机范围、散布与旋转基准

固定值使各副本保持一致，随机值使每个副本的参数在两个限值之间变化。

1. **创建**　选中矢量形状，按 **F5** 打开 `窗口 > 画笔`，点**新建画笔 > 散点画笔**。用**画笔工具**（**B**）绘制路径，或点缩略图应用到已有描边。
2. **设置密度**　选**随机**，可试**大小 45–110%**、**间距 60–130%**。间距越小，副本越密。固定大小可单独观察间距的作用。

![散点画笔的大小与间距 · 固定大小与间距 · 随机大小与间距](./assets/setup.svg)

3. **设置散布**　0% 时副本沿中心线排列。**−180% 至 +180%** 可让中心分布在两侧。上下限同号可使副本偏向一侧。
4. **选择旋转基准**　**旋转相对于**设为**页面**时使用固定轴，设为**路径**时跟随局部切线。**−25° 至 +25°** 的随机旋转会围绕所选基准变化。
5. **更新**　选**淡色**可用描边色为黑色原稿着色。双击画笔，修改后选**应用到描边**更新已有描边。`对象 > 扩展外观` 可将副本转为独立对象。

![沿曲线两侧散布 · 紧贴中心线 · 分布到两侧并随路径转向](./assets/result.svg)
