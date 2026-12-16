---
name: affinity-photo-perspective-mesh-warp
title: "实时透视与网格环绕控制点"
description: "校正平面，把图层投到四边形中，或只变形指定网格区域。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["畸变", "实时滤镜", "透视", "目的地", "网格环绕"]
sources:
  - title: "Affinity Photo 2 · 透视滤镜"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_perspective.html"
  - title: "Affinity Photo 2 · 网格环绕"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/filter_meshWarp.html"
  - title: "Affinity Photo 2 · 网格环绕"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/SizeTransform/meshWarping.html"
---

# 实时透视与网格环绕控制点

校正平面，把图层投到四边形中，或只变形指定网格区域。

1. 打开 **图层 > 新建实时滤镜图层 > 畸变 > 透视**。用 **源** 模式将四角对准会聚线，图像保持静止。映射区域将按画布校正。

2. 在 **目的地** 模式下，图像跟随角点变形。开启 **显示网格** 辅助对齐。实时滤镜只支持单平面，**滤镜 > 畸变 > 透视** 还支持双平面与 **自动剪切**。

![实时透视与网格环绕控制点 · 透视 · 目的地 · 网格环绕](./assets/controls.svg)

3. 局部变形可在实时畸变滤镜中选 **网格环绕**。双击顶边加竖线，双击侧边加横线，双击内部添加交点。

4. 在 **目标** 模式拖动节点、切线手柄或区域中心。按住 **Shift** 单击可多选节点。**平滑化** 联动切线形成连续弯曲。单击 **完成** 后可双击滤镜修改。
