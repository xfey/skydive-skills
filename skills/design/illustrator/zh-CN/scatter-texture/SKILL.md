---
name: illustrator-scatter-texture
title: "用散点画笔沿曲线铺颗粒"
description: "随机改变大小、间距与横向散布，让颗粒顺着可编辑路径排列。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [散点画笔, 颗粒, 随机, 纹理]
sources:
  - title: "创建画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "画笔面板概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "修改画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# 用散点画笔沿曲线铺颗粒

用略不规则的扁椭圆做颗粒，转动时才能看出方向变化。

1. 选中一个 **6 × 3 px** 的黑色实心颗粒，打开 `窗口 > 画笔`，点**新建画笔 > 散点画笔**。先用 **1 pt** 描边试画。
2. 把**大小**和**间距**都设为**随机**。试**大小 45–110%**、**间距 60–130%**。缩小间距会让颗粒更密。

![改变单颗粒的排列节奏，固定大小与间距，随机大小与间距](./assets/setup.svg)

3. 把**散布**设为**随机**，范围 **−180% 到 +180%**。正负两侧取相同幅度，让颗粒分布在路径两边。
4. 将**旋转相对于**设为**路径**，**旋转**随机范围设为 **−25° 到 +25°**。着色方法选**淡色**，用描边颜色控制颗粒。
5. 用**画笔工具（B）**画弧线。颗粒越界时双击画笔缩小散布范围，选**应用到描边**更新已有弧线。

![沿曲线两侧散布，紧贴中心线，分布到两侧并随路径转向](./assets/result.svg)
