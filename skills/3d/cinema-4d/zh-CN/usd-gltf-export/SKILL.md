---
name: cinema-4d-usd-gltf-export
title: "USD 层、USDZ 打包与 glTF 动画"
description: "按场景结构、烘焙纹理或紧凑动画交付选择交换选项。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["glTF", "USD", "USDZ", "GLB"]
sources:
  - title: "Cinema 4D 2026 · USD Export Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FUSDEXPORTER.html"
  - title: "Cinema 4D 2026 · USD Export Options · Settings"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FUSDEXPORTER-USDEXPORTER_GROUP_SETTINGS.html"
  - title: "Cinema 4D 2026 · USD Export Options · Materials"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FUSDEXPORTER-USDEXPORTER_GROUP_MATERIALS.html"
  - title: "Cinema 4D 2026 · glTF Export Settings"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FGLTFEXPORTER.html"
  - title: "Cinema 4D 2026 · glTF Export Settings · Animation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FGLTFEXPORTER-GLTFEXPORTER_GROUP_ANIMATIONS.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# USD 层、USDZ 打包与 glTF 动画

按场景结构、烘焙纹理或紧凑动画交付选择交换选项。

- 在**文件 → 导出 → USD**选择层文件，或用压缩的 .usdz 打包。重复源启用实例，再指定摄像机、几何、UV 和法线。

- 程序材质需转换为位图时启用**烘焙材质**，按 UV 覆盖率设置宽高。角色交换启用蒙皮，先把程序关节运动烘焙成关键帧。

![USD (层与实例) · USDZ (压缩包) · GLB (动画)](./assets/controls.svg)

- 在**文件 → 导出 → glTF**选择 .gltf 或二进制 .glb。使用基础颜色、金属度和粗糙度输入，烘焙渲染器专属节点。支持转换时不透明度优先于透射。

- 在**动画**按需选择变换、变形或蒙皮。计算后的变换用烘焙动画。每点只导出最强的四个关节权重。标准化权重，将无权重点分配给根关节。任意点级动画可改用几何缓存。
