---
name: blender-gltf-export-pbr
title: "glTF 轴向转换、PBR 纹理与形态键导出"
description: "选择 GLB 或分离文件，保留金属度与糙度通道并导出兼容的动画数据。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["glTF 2.0", "GLB", "形态键", "PBR", "+Y 向上"]
sources:
  - title: "Blender 4.5 · glTF 2.0"
    url: "https://docs.blender.org/manual/zh-hans/4.5/addons/import_export/scene_gltf2.html"
  - title: "Blender 5.0 · glTF 2.0"
    url: "https://docs.blender.org/manual/zh-hans/5.0/addons/import_export/scene_gltf2.html"
---

# glTF 轴向转换、PBR 纹理与形态键导出

glTF 使用米与右手 Y 向上坐标系。Blender 导出时转换 Z 向上的场景，导入时做逆转换。

- 用 **文件 → 导出 → glTF 2.0** 或 **F3 → 导出 glTF 2.0**。单个二进制包选 **.glb**，外部编辑纹理时选 **.gltf** 并保留独立二进制文件和纹理。

- 标准 glTF 保留 **变换 → +Y 向上**。按米建模时，1 米导出为一个单位，无需再手动旋转 90°。

- 图像接 **原理化 BSDF**。打包图设非色彩，经 **分离颜色** 将绿接糙度、蓝接金属度。不支持的程序化节点先烘焙成图像。

![坐标与单位约定](./assets/controls.svg)

- 形变目标开启 **数据 → 形态键**，关闭 **应用修改器** 保持顶点对应。**动画 → 模式** 按关联动作选 **动作**，按轨道划分片段选 **NLA 轨道**。

- 两种格式均用 **文件 → 导入 → glTF 2.0**。外部资源保留相对 .gltf 文件的路径。UV 缝合边与分离法向可能增加导出顶点数。
