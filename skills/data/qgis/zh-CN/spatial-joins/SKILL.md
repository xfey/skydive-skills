---
name: qgis-spatial-joins
title: "空间连接、汇总行与空间索引"
description: "设置按位置连接属性的匹配数量、汇总方式和未匹配记录处理。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["一对一", "一对多", "汇总", "创建空间索引", "按位置连接属性"]
sources:
  - title: "QGIS 3.44 · 矢量通用算法"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectorgeneral.html#join-attributes-by-location"
---

# 空间连接、汇总行与空间索引

目标层提供输出几何，空间谓词和连接方式决定每个几何出现几次。

1. 在 **数据处理 → 工具箱** 对支持的源运行 **创建空间索引**，加速反复空间查询。索引按外框减少候选项，空间谓词再判断几何关系。

2. 打开 **按位置连接属性**。先选保留几何的图层，再选比较层与谓词。**相交** 包含边界接触。限定复制字段并加前缀。

![一个目标匹配三项](./assets/controls.svg)

3. 有方向的谓词须区分主次。面包含点时，点内含于面。交换输入后应改用对应的反向谓词。

4. 在 **连接类型** 中，一对多为每个匹配项复制目标行。一对一取首个匹配或重叠最大项。首个匹配取决于遍历顺序。

5. 用 **按位置连接属性 (汇总)** 把计数、总和或均值附到单个目标行。取消丢弃选项可保留无匹配的目标。
