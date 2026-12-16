---
name: sketchup-texture-pins
title: "固定图钉与自由图钉"
description: "围绕基点旋转贴图、单向错切或校正照片中的四边形。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["纹理位置", "固定图钉", "自由图钉", "错切"]
sources:
  - title: "SketchUp · Positioning Textures"
    url: "https://help.sketchup.com/zh-cn/sketchup/positioning-textures"
  - title: "SketchUp · Importing and Using 2D Images"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-and-using-2d-images"
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/zh-cn/sketchup/editing-materials"
---

# 固定图钉与自由图钉

**文件 → 导入 → 用作纹理**把图像贴到面上。右键贴图面 → **纹理 → 位置**。若无此菜单，先进入所在群组或组件。

- 在**固定图钉**模式拖红钉平移，选容易识别的特征作锚点。绿钉绕红钉转动可旋转，远离红钉可放大图案。

- 蓝钉可单向缩放或错切，黄钉可调整透视变形。观察网格，判断相邻平铺单元的接缝是否连续。

![固定  ·  红钉为轴，绿钉旋转 · 自由  ·  四角校正](./assets/controls.svg)

- 右键网格，取消**固定图钉**，切换为四枚白色自由钉。单击松开可提起图钉，再单击原图特征点重新落钉。

- 把每枚已定位的图钉拖向对应模型角点。按周边顺序对应四角，避免图像翻折。这样可把照片中的四边形校正到目标面。

- 右键可**旋转、翻转**或**重置**。单击网格外确认。其他使用同一材质的面保留各自的位置。
