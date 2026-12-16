---
name: gimp-displace-map
title: "置换贴图与坐标模式"
description: "把灰度变化转换成水平、竖直或极坐标扭曲。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["置换", "方向贴图", "规则网格", "置换网格", "滤镜"]
sources:
  - title: "GIMP 3.0 — Displace"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-displace.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-layer-effects.html"
---

# 置换贴图与坐标模式

贴图控制有方向的位移。中灰接近中性，黑白作用方向相反。

`滤镜 > 映射 > 置换`

1. 准备与目标同尺寸的贴图。辅助输入可能要求合并，先再制目标。
2. 选笛卡尔坐标模式，分别点图像选择器指定水平和竖直贴图。
3. 将一轴数量设为零以单独观察另一轴。活动轴试 **5–15 px**，改变正负号可反向。

![方向贴图 · 规则网格 · 置换网格](./assets/diagram.svg)

4. 模糊贴图可得到平顺弯曲。硬边会产生突变。仅在相对边应相接时选择环绕。
5. 切换极坐标模式做径向和角向置换。加大角向扭曲前先重定位中心。
