---
name: after-effects-face-landmark-attach
title: "脸部跟踪：特征点与图层空间转换"
description: "选择详细特征跟踪，用 toComp() 将动态控点转换为合成坐标。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["脸部跟踪", "人脸跟踪点", "toComp", "图层空间"]
sources:
  - title: "After Effects 中的人脸跟踪"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-faces/facetracking.html"
  - title: "After Effects 中的表达式语言"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
---

# 脸部跟踪：特征点与图层空间转换

**脸部跟踪（仅限轮廓）** 生成蒙版路径关键帧。**脸部跟踪（详细功能）** 还提供素材图层局部坐标中的动态效果控点。

1. 把二维素材命名为 `Face`。从光线清楚的正脸帧开始，画椭圆蒙版宽松地圈住一张脸，蒙版模式设为 **无**。

2. 选蒙版，打开 `窗口 > 跟踪器`，选 **方法 > 脸部跟踪（详细功能）**，先分析几帧，再从参考帧分别往前后跟踪。

![特征点转合成坐标、脸部蒙版、特征点、叠加图形](./assets/diagram.svg)

3. 选 Face 按 **E**，展开 **人脸跟踪点**，选取需要引用的特征点。使用没有父级的二维目标层，使其 **位置** 按合成坐标取值。

4. 按住 **Option**（Windows **Alt**）单击目标层的 **位置** 秒表，用表达式关联器指向特征点。将生成的控点引用放进 `thisComp.layer("Face").toComp( )` 的括号内。

5. 末尾加 ` + [0,-12]` 即可上移 12 像素。坐标转换会考虑素材层的缩放和位置。单个点只提供平移。
