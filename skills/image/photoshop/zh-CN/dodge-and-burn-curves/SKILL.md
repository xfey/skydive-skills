---
name: photoshop-dodge-and-burn-curves
title: "双曲线磨皮与黑白观察层"
description: "用两条曲线和黑色蒙版分开提亮、压暗，借助黑白观察层修匀皮肤明暗过渡。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [双曲线磨皮, 加深减淡, 黑白观察层, 蒙版, 人像精修]
sources:
  - title: "在 Photoshop 中使用“曲线调整”"
    url: "https://helpx.adobe.com/cn/photoshop/using/curves-adjustment.html"
  - title: "Retouching Skin with Dodging and Burning - Retouching Academy"
    url: "https://retouchingacademy.com/retouching-skin-with-dodging-and-burning/"
  - title: "人物磨皮，用高低频给人物进行磨皮 - 磨皮教程 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2023/150420.html"
---

# 双曲线磨皮与黑白观察层

将暗凹和旁边的亮边分开修，保留塑造脸颊体积的大块阴影。

1. 用 `图层 > 新建调整图层 > 曲线` 建两层。在 **属性** 中分别给 RGB 曲线加一个点，按 **输入 → 输出** 设为 **提亮 128→166** 和 **压暗 128→94**。两层混合模式都选 **明度**，减少偏色。
2. 依次选中两个白色蒙版，分别按 **Cmd+I**（Windows **Ctrl+I**）反相为黑色。

![两条曲线方向相反，黑白端点保持原位](./assets/curve.svg)

3. 在上方选 `图层 > 新建调整图层 > 黑白`，再加一层曲线，设 **64→48、192→208**。只选顶部这两层，按 **Cmd+G**（Windows **Ctrl+G**）编为 **观察** 组，组混合模式保留 **穿透**。
4. 在 100% 视图下用白色 **画笔（B）**，模式 **正常**，**硬度 0%、不透明度 100%、流量 1–3%**。笔尖与斑块等宽。暗斑在提亮蒙版上短刷，亮边在压暗蒙版上短刷。前景色和背景色为白、黑时，按 **X** 换黑色可局部回退。
5. 隐藏观察组看彩色效果。修脸颊或额头的大块过渡时，缩小视图并放大笔尖。输出时保持观察组隐藏。

![观察组内的对比曲线和黑白层位于两张黑色蒙版上方](./assets/stack.svg)

![局部提亮与压暗修匀斑块，同时保留光照方向](./assets/before-after.png)
