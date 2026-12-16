---
name: keynote-model-rotation
title: "USDZ 三维旋转与嵌入式动画"
description: "精确设置模型方向，播放内嵌动画，或在两页间过渡到新姿态。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["USDZ", "3D 旋转", "在幻灯片放映中播放", "神奇移动"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中添加 3D 对象 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tane2b2f4354/mac"
  - title: "在 Mac 上 Keynote 讲演中的幻灯片之间添加过渡 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanff5ae749e/16.0/mac/1.0"
---

# USDZ 三维旋转与嵌入式动画

精确设置模型方向，播放内嵌动画，或在两页间过渡到新姿态。

1. 选`插入媒体 > 选取文件`，选择 `.usdz`、`.usda` 或 `.usdc` 文件并点按**插入**。拖移中央旋转按钮可改变模型朝向。

2. 在`格式 > 3D 对象 > 3D 旋转`中输入 X、Y、Z 轴角度。**还原旋转**将三轴归零。

3. 只有内嵌动画的模型才显示右下角播放按钮。勾选**在幻灯片放映中播放**可自动启动这段动画。

![3D 对象（USDZ），3D 旋转（X · Y · Z），播放（嵌入式动画）](./assets/diagram.svg)

4. 要自定转动角度，在导航器按 ⌘D 复制幻灯片，在副本上旋转模型。对第一页应用`动画效果 > 添加效果 > 神奇移动`。

5. 其他文件格式和 iCloud 版 Keynote 讲演显示二维图像。保留 Keynote 源文件才能继续编辑模型朝向。
