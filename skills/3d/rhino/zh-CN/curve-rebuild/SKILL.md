---
name: rhino-curve-rebuild
title: "重建点数与公差逼近"
description: "用均匀或自适应布点平衡控制点数量与偏差。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Rebuild", "RebuildCrvNonUniform", "FitCrv", "重建", "重新逼近公差"]
sources:
  - title: "McNeel · Rhino 8 · Rebuild"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/rebuild.htm"
  - title: "McNeel · Rhino 8 · FitCrv"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/fitcrv.htm"
---

# 重建点数与公差逼近

指定点数便于控制编辑结构，指定公差则约束新旧曲线的距离。

- 用**编辑 → 重建** `_Rebuild` 同时设置**点数**与**阶数**。内部节点无重复的非周期曲线若有 8 点、3 阶，就有 5 个跨距。

- 点**预览**查看**最大偏差值**，偏差超限时增加点数。若两端与别的曲线衔接，启用**维持端点的正切方向**。

![重建点数与公差逼近 · 重建 / 重新逼近公差](./assets/controls.svg)

- 用**非均匀重建曲线** `_RebuildCrvNonUniform` 设**要求的公差**和**最大点数**。达到点数上限后，以实际偏差为准。

- **重新逼近公差** `_FitCrv` 生成非有理曲线，在弯曲处缩短节点间距。给定阶数和逼近公差，关闭**删除输入物件**可对比原线。
