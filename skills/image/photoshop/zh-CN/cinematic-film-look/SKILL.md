---
name: photoshop-cinematic-film-look
title: "胶片电影感与红色光晕"
description: "用曲线抬黑压白，从亮部提取红色光晕，再叠加细颗粒。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [胶片感, 卤光, 红色光晕, 曲线, 颗粒, 滤色]
sources:
  - title: "在 Photoshop 中使用“曲线调整”"
    url: "https://helpx.adobe.com/cn/photoshop/using/curves-adjustment.html"
  - title: "使用 Photoshop 中的高级混合选项"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/apply-layer-effects/use-advanced-blending-options.html"
  - title: "3 ways to Crush/Lift the Blacks in Photoshop (Easy film look) - Shutter...Evolve"
    url: "https://www.shutterevolve.com/3-ways-crushlift-blacks-photoshop-easy-film-look/"
  - title: "Film Effects in Photoshop and Lightroom: 10 Epic Looks"
    url: "https://phlearn.com/tutorial/advanced-cinematic-and-film-effects-in-photoshop/"
  - title: "Dehancer | Halation"
    url: "https://www.dehancer.com/learn/article/halation"
---

# 胶片电影感与红色光晕

先提取高光，再压缩反差。让模糊层只参与红通道混合，光晕就会集中在高反差边缘。

1. 选中最上方可见图层，按 **Shift+Option+Cmd+E**（Windows **Shift+Alt+Ctrl+E**）盖印可见图层，命名为 **光晕**。
2. 在盖印层按 **Cmd+L**（Windows **Ctrl+L**）打开 `图像 > 调整 > 色阶`。RGB **输入色阶** 设为 **210 / 1.00 / 250**。调整输入黑场，直到黑底上只剩最亮的边缘和高光。
3. 选 `滤镜 > 模糊 > 高斯模糊`，长边 4000 像素时半径取 **8–20 像素**。设为 **滤色**，**不透明度 25–45%**。进入 `图层 > 图层样式 > 混合选项 > 高级混合`，只勾选 **R**，取消 **G** 和 **B**。滤色会隐去黑底，只让红光沿高光边缘扩散。

![光晕层用滤色且只参与红通道混合，上方是胶片曲线与颗粒](./assets/stack.svg)

4. 在上方选 `图层 > 新建调整图层 > 曲线`。在 **属性** 中按 **输入 → 输出** 设置 RGB 点位 **0→16、55→50、128→130、205→216、255→242**。首尾两点直接移动原有端点。
5. 在顶部按 **Shift+Cmd+N**（Windows **Shift+Ctrl+N**）新建图层。用 `编辑 > 填充` 填入 **50% 灰色**，再用 `滤镜 > 杂色 > 添加杂色`，数量 **5–8%**，选 **高斯分布**，勾选 **单色**。设为 **柔光**，不透明度 **30–50%**。

![RGB 曲线抬高黑场并压缩最亮的白色](./assets/curve.svg)

![夜灯插画添加胶片曲线、红色光晕和细颗粒前后对比](./assets/before-after.png)
