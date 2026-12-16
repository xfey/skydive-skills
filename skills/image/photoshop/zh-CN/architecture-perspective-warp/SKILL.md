---
name: photoshop-architecture-perspective-warp
title: "透视变形的平面布局、边缘吸附与锁定"
description: "在版面模式拼接四边形，在变形模式锁定指定边线或自动校正透视。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [透视变形, 建筑, 梯形畸变, 垂直线]
sources:
  - title: "在 Photoshop 中定义平面以调整透视 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/clean-restore-images/define-planes-to-adjust-perspective.html"
  - title: "在 Photoshop 中调整图像透视 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/clean-restore-images/manipulate-the-planes-to-adjust-perspective.html"
---

# 透视变形的平面布局、边缘吸附与锁定

透视变形通过调整平面校正线条汇聚。若直线因桶形或枕形畸变而弯曲，先用 `滤镜 > 镜头校正` 修正。

1. 按 **Cmd+J**（Windows **Ctrl+J**）复制，选 `编辑 > 透视变形`，也可按 **Cmd+F**（Windows **Ctrl+F**）搜索 `透视变形`。在 **版面** 模式拖出四边形，四边与同一平面的透视线对齐。
2. 在共用边附近绘制另一个四边形，边线变蓝时松手吸附。共用边会联动，需要独立控制时留出间隙。
3. 切换至 **变形**，拖动角点。按住 **Shift** 单击接近水平或垂直的边，将其拉直并锁定。锁定边呈黄色，再次操作即可解锁。

![两个立面，立柱汇聚，共用边，锁定立边](./assets/diagram.svg)

4. 三个自动校正按钮分别拉平水平线、拉直垂直线或同时校正两轴。只选一轴可保留另一方向的透视汇聚。
5. 按 **Return**（Windows **Enter**）提交。隐藏下层原图，用 **裁剪工具（C）** 裁掉透明楔形边。

![平面控制，版面，变形，自由边](./assets/settings.svg)
