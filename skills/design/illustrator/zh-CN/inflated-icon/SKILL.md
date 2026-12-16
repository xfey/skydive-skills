---
name: illustrator-inflated-icon
title: "给膨胀式 3D 图标布光并渲染"
description: "对比膨胀与凸出的轮廓，调节高光和环境光，再用光线追踪输出。"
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

# 给膨胀式 3D 图标布光并渲染

宽边圆角星形能留出柔和的高光面。轮廓里过窄的凹口在膨胀后容易消失。

1. 选中填色路径，打开 `窗口 > 3D 和素材`。在**对象**中先试**凸出**，**深度 20 pt**，观察平整正面和侧壁。
2. 切换为**膨胀**获得鼓起的正面。轻拖画布上的旋转构件露出体积，观察内凹处是否仍然分明。

![同一颗星的两种体积，凸出形成平面和侧壁，膨胀形成鼓面](./assets/setup.svg)

3. 在**素材**中用默认基础素材。到**光照**把光源拖到左上方，先试**强度 80%、软化度 60%**。
4. 暗面失去颜色时提高**环境光**。降低软化度可让高光更集中，提高则让明暗边界变柔。
5. 打开**渲染设置**，开启**光线追踪**，设**质量 > 高**并点**渲染**。导出大图前在此检查光栅分辨率。

![安排主光源，左上方的集中高光，柔化边缘，补环境光](./assets/result.svg)
