---
name: blender-fbx-scale-animation
title: "FBX 单位缩放、轴向转换与骨架烘焙"
description: "按目标软件配置单位与朝向，筛选形变骨骼并设置动画采样。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["FBX", "应用单位", "前进轴", "骨架", "烘焙动画"]
sources:
  - title: "Blender 4.5 · FBX"
    url: "https://docs.blender.org/manual/zh-hans/4.5/addons/import_export/scene_fbx.html"
  - title: "Blender 4.5 · FBX（实验性）"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/import_export/fbx.html"
  - title: "Blender 5.0 · FBX"
    url: "https://docs.blender.org/manual/zh-hans/5.0/files/import_export/fbx.html"
---

# FBX 单位缩放、轴向转换与骨架烘焙

FBX 可在元数据和变换中表达单位。是否需要额外换算取决于接收端如何读取这些数据。

- 选择 **文件 → 导出 → FBX**。**变换** 从 **缩放 1** 和 **应用单位** 开始。**应用缩放** 控制单位与自定义比例如何分配到物体变换和 FBX 元数据。

- 接收端要求 Y 向上、负 Z 向前时选 **前进 −Z、上 Y**。按目标软件约定设置，骨骼主轴与次轴另行决定骨骼朝向。

- 在 **骨架** 勾选 **仅形变骨骼** 过滤无关控制骨。接收端无需末端骨骼时关闭 **添加叶骨**。必要父骨仍可能导出。

![只进行一次单位换算](./assets/controls.svg)

- 仅导出活动动画时启用动画烘焙，关闭 **全部动作** 与 **NLA 片段**。约束运动可用 **采样率 1、简化 0** 密集采样。

- 用 **文件 → 导入 → FBX**。原生导入器在 4.5 为实验功能，5.0 为正式功能。先用缩放 1。若 1 米变成 100 米，先排查重复厘米换算，再考虑骨架缩放。
