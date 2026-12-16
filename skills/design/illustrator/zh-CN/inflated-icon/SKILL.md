---
name: illustrator-inflated-icon
title: "3D 和素材：凸出、膨胀、光照与光线追踪"
description: "3D 和素材面板可在可编辑路径上控制深度、表面曲率、光照方向与渲染质量。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [3D 和素材, 膨胀, 凸出, 光照, 光线追踪]
sources:
  - title: "创建 3D 矢量图稿"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/create-3d-graphics/create-3d-vector-artwork.html"
  - title: "“3D 和素材”面板选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/create-3d-graphics/3d-materials-panel-options.html"
  - title: "渲染 3D 矢量图稿"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/create-3d-graphics/render-3d-vector-artwork.html"
---

# 3D 和素材：凸出、膨胀、光照与光线追踪

先定形状再布光。同一光源在平面与曲面上的反射分布不同。

1. **凸出**　按 **V** 选中填色路径，在 `窗口 > 3D 和素材` 选**对象 > 凸出**。增大**深度**，侧壁会从平整正面向后延伸。
2. **膨胀**　切换为**膨胀**可获得鼓起的表面。拖动画布上的旋转构件观察侧面。狭窄凹口会限制可形成圆弧的空间。

![凸出与膨胀 · 凸出形成平面和侧壁 · 膨胀形成鼓面](./assets/setup.svg)

3. **定位光源**　在**光照**中拖动球面上的光源。**强度**控制亮度，**软化度**使光线更柔和。可从强度 80%、软化度 60% 开始。
4. **区分反射与补光**　提高**环境光**照亮暗面。在**素材**中提高**粗糙度**可让反射更分散、边界更柔和。
5. **渲染**　在**渲染设置**开启**光线追踪**。编辑时用较低质量，最终渲染选**高**。按输出尺寸设置光栅分辨率。可在 `窗口 > 外观` 重新打开实时效果。

![安排主光源 · 左上方的集中高光 · 柔化边缘，补环境光](./assets/result.svg)
