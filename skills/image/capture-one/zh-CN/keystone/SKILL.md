---
name: capture-one-keystone
title: "梯形校正参考线、四点校正与宽高比"
description: "整体倾斜用旋转修正，透视造成的线条汇聚用梯形校正处理。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["梯形校正", "垂直", "水平", "宽高比", "倾斜", "Keystone", "Vertical", "Horizontal", "Aspect", "Skew"]
sources:
  - title: "Keystone correction"
    url: "https://support.captureone.com/hc/en-us/articles/360002588058-Keystone-correction"
  - title: "Tool Tabs: Shape"
    url: "https://support.captureone.com/hc/en-us/articles/360002480798-Tool-Tabs-Shape"
  - title: "Capture One 16.9.1 发行说明"
    url: "https://support.captureone.com/hc/zh-cn/articles/40617282859677"
---

# 梯形校正参考线、四点校正与宽高比

整体倾斜用旋转修正，透视造成的线条汇聚用梯形校正处理。

1. 打开**形状 > 梯形校正 > 参考线**。竖边汇聚选**垂直**，横边汇聚选**水平**，两个方向都偏则用完整梯形校正光标。

2. 将四个标记放在两条本应平行的边上。完整校正时对齐同一平面矩形的四角。方向键微调橙色活动点。

![垂直 (两条竖边) · 水平 (两条横边) · 完整校正 (四个角点)](./assets/controls.svg)

3. 点查看器内的**应用**。降低**数量**可保留部分透视。在**滑块**页分别微调垂直、水平与**倾斜**。

4. 用**宽高比**校正拉伸，范围为 −50（减半）到 +100（加倍）。变换改变可用边缘后再裁剪。
