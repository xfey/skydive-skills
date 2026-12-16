---
name: unreal-engine-shadow-maps
title: "虚拟阴影贴图与定向光级联"
description: "调节缓存页复用，或按距离分配传统阴影分辨率。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Virtual Shadow Maps", "CSM", "Shadow Map Method"]
sources:
  - title: "Epic Games · 虚幻引擎中的虚拟阴影贴图"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎项目设置的渲染设置"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings?application_version=5.6"
---

# 虚拟阴影贴图与定向光级联

**项目设置 → 引擎 → 渲染 → 阴影 → 阴影贴图方法**

调节缓存页复用，或按距离分配传统阴影分辨率。

- 选择**虚拟阴影贴图（VSM）**呈现Nanite精细细节。VSM按需渲染页并跨帧复用有效页。

- 在支持的平台打开**有光照 → 虚拟阴影贴图 → 缓存页**。移动光源会使大量页失效，移动投影物会使包围盒相交页失效。

- 定向光源用**光源角度**，局部光源用**光源半径**调整半影大小。增大光源可能显露采样噪点。

![VSM / 缓存页 · CSM / 距离分段 · 光源角度 / 柔和度](./assets/controls.svg)

- 传统**阴影贴图**路径下，选择定向光源 → 级联阴影贴图。按移动性设置**动态阴影距离**和**动态阴影级联数量**。

- 提高**分布指数**可让细节集中到近处。**过渡比例**柔化级联接缝。这些CSM设置不参与VSM分页。

- 缓存页视图中，绿色表示已缓存，红色表示未缓存，蓝色表示静态页已缓存而动态内容未缓存。
