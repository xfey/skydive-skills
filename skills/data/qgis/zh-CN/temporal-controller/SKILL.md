---
name: qgis-temporal-controller
title: "时态控制器的时间间隔与动画导出"
description: "将要素时间映射到各帧时间窗并导出有序图像序列。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["固定范围", "动画时态导航", "累计范围", "时态", "动态时态控制"]
sources:
  - title: "QGIS 3.44 · 地图视图"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/map_view.html#the-temporal-controller-panel"
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#temporal-properties"
---

# 时态控制器的时间间隔与动画导出

时态导航按每个图层或要素的时间区间与当前帧时间窗的交集控制显示。

1. 在 **图层属性 → 时态** 启用 **动态时态控制**。时间戳选 **日期/时间字段**，区间选 **起始和终止日期/时间分开的字段**。点事件可按需指定持续时间。

2. 打开 **视图 → 面板 → 时态控制器**。单一时间窗选固定范围导航，序列选 **动画时态导航**。从图层取得 **范围** 或输入端点。

![三帧的时间窗](./assets/controls.svg)

3. **步长** 决定每帧代表的时长，播放帧率控制观看速度。**累计范围** 固定起点，仅推进终点。

4. 拖动时间滑块，点 **导出动画**。指定范围、图像尺寸和 `frame_####.png` 等文件名模板。井号会替换为补零帧号。
