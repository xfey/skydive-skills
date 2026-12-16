---
name: blender-data-transfer-normals
title: "数据传递的面拐法向与映射距离"
description: "按拓扑或空间插值传递分离法向，限制跨层采样距离。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据传递", "自定义法向", "面拐数据", "映射"]
sources:
  - title: "Blender 4.5 · 数据传递修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/modify/data_transfer.html"
  - title: "Blender 4.5 · 几何数据"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/properties/custom_data.html"
---

# 数据传递的面拐法向与映射距离

法向记录在面拐上，共用一个顶点的相邻面可以有不同的着色方向。

- 在接收网格上执行 **F3 → 平滑着色**，点 **修改器 → 添加修改器 → 数据传递**，将参照网格设为 **源**。

- 开启 **面拐数据 → 自定义法向**。目标缺少相应层时点 **生成数据层**。

- **拓扑** 按索引配对，要求拓扑与顺序对应。面划分不同时用 **最近的面插值** 在源面内采样。

![面拐对应关系](./assets/controls.svg)

- 按世界空间对齐时启用 **物体变换**（源旁的坐标轴图标）。空间映射的 **最大距离** 略大于对应表面间距，同时小于到无关面的距离。

- 用 **替换**、系数 **1** 完全传递，顶点组可限制范围。先完成拓扑修改，后续重写法向的修改器可能覆盖传递结果。
