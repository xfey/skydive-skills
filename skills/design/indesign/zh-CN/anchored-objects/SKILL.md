---
name: indesign-anchored-objects
title: "行内、行上方与相对于书脊的锚定对象"
description: "将框架锚定到插入点，以文字行、边距或书脊为基准控制位置。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["锚定对象", "行内", "行上方", "相对于书脊"]
sources:
  - title: "创建和定位锚定对象"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/transform-and-arrange-objects/create-position-anchored-objects.html"
  - title: "变换锚定对象"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/transform-and-arrange-objects/transform-anchored-objects.html"
  - title: "管理和更新锚点对象"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/transform-and-arrange-objects/manage-update-anchored-objects.html"
---

# 行内、行上方与相对于书脊的锚定对象

锚定标记随文字移动。位置模式决定对象占用行内空间还是跟随独立参照点。

1. **插入**　在文章中放置插入点，选 `对象 > 锚定对象 > 插入`，指定内容类型和尺寸。已有对象可剪切后在插入点粘贴为行内对象。

2. **行内与行上方**　行内对象以基线为准，可调 Y 偏移量。行上方对象在锚点所在行上方独占一行，可设对齐和前后间距。

![行内 · 对象参与行内排版 · 自定义 · 相对于书脊 · 对象在左右页外侧镜像定位](./assets/anchored-objects.svg)

3. **自定义**　选中框架，在 `对象 > 锚定对象 > 选项` 选自定义。依次指定锚定对象参考点和锚定位置参考点。X 相对于页面边距，Y 相对于行基线。偏移量决定两点间距。

4. **镜像**　启用**相对于书脊**，选外侧参考点，边注对象在换页时随之换边。勾选保持在顶部/底部栏边界内可限定纵向移动范围。
