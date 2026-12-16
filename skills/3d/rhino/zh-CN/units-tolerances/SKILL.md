---
name: rhino-units-tolerances
title: "模型单位、绝对公差与角度公差"
description: "用最小特征尺寸和接缝间隙判断文件公差是否合适。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["DocumentProperties", "Join", "模型单位", "绝对公差", "角度公差"]
sources:
  - title: "McNeel · Rhino 8 · 单位属性"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/documentproperties/units.htm"
  - title: "McNeel · Rhino 8 · Join"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/join.htm"
  - title: "McNeel · Rhino 8 · DocumentProperties"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/documentproperties.htm"
---

# 模型单位、绝对公差与角度公差

打开**文件 → 属性 → 单位** `_DocumentProperties`。模型单位用于几何物件，图纸单位用于图纸配置。

- 切换单位时选择缩放可保持实际尺寸。1 英寸转换后为 25.4 毫米，拒绝缩放则保留数值 1。

- **绝对公差**用于修剪、偏移和布尔求交等近似计算。可从 0.001 至 0.01 个模型单位起设，最小特征尺寸至少取公差的 10 倍。

![模型单位、绝对公差与角度公差 · 公差 t / 组合判定 / 最小特征](./assets/controls.svg)

- 曲面边缘的**组合** `_Join` 按两倍绝对公差检查间隙。组合会记录邻接关系，保留面的形状。事后调小公差不会重算旧接缝。

- **角度公差**以度表示，影响正切判定。显示精度只控制读数的小数位数。
