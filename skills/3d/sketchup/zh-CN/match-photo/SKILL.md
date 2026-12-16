---
name: sketchup-match-photo
title: "照片匹配消失点与比例"
description: "用两组正交方向还原相机朝向，让照片与模型对位。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["照片匹配", "消失点", "原点", "投影纹理"]
sources:
  - title: "SketchUp · Photo Matching"
    url: "https://help.sketchup.com/zh-cn/sketchup/matching-photo-model-or-model-photo"
  - title: "SketchUp · Importing and Using 2D Images"
    url: "https://help.sketchup.com/zh-cn/sketchup/importing-and-using-2d-images"
  - title: "SketchUp · 查看模型"
    url: "https://help.sketchup.com/zh-cn/sketchup/viewing-model"
---

# 照片匹配消失点与比例

**相机 → 匹配新照片**或**文件 → 导入 → 新建匹配照片**会创建场景。选未裁切的照片，画面中应能识别两组互相垂直方向的长平行边。

- 把两条红色控制条的端点分别拖到现实中平行于 X 轴的两条边上。绿色一组对准 Y 方向。每组延长后交于各自消失点，两点连线决定地平线。

- 把坐标原点放在照片与模型共有的已知角点。参考竖边检查蓝轴方向。先细调长控制条，再调整比例。

![两个消失点 · 原点与竖向比例](./assets/controls.svg)

- 沿蓝轴拖动，让已知模型长度吻合照片。新建几何时将网格**间距**设为已知距离，再对齐网格。单击**完成**。

- 从原点沿推导轴描绘。环绕检查深度后，单击匹配场景标签恢复精确相机位置与照片叠加。

- 几何体对齐后使用**照片匹配 → 从照片投影纹理**。照片只能提供可见一侧的有效像素。遮挡面或斜得厉害的面需另一个视角或材质。
