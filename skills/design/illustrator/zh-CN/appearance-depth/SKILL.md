---
name: illustrator-appearance-depth
title: "用外观面板给徽章叠双边框和立体投影"
description: "在外观面板排列多重填充与描边，只给底层填充添加变换副本。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [外观, 变换, 多重描边, 多重填色, 图形样式]
sources:
  - title: "创建多种填充和描边"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/create-multiple-fills-and-strokes.html"
  - title: "编辑外观属性"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/apply-graphic-styles/edit-appearance-attributes.html"
  - title: "Illustrator 中的扭曲和变换效果"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/distort-and-transform-effects-in-illustrator.html"
  - title: "设置图形外观样式"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/apply-graphic-styles/apply-graphic-styles.html"
---

# 用外观面板给徽章叠双边框和立体投影

一个徽章只用一条轮廓，就能做出 2 pt 米白边、3 pt 深色外框和错位投影。

1. 选中闭合路径。在 `窗口 > 外观` 中把橙色**填充**拖到居中的 **4 pt** 米白**描边**上方，盖住描边内侧的一半。
2. 点**添加新描边**，设深蓝色 **10 pt**，拖到米白描边下方。外侧露出的深蓝宽度为 (10 − 4) ÷ 2 = **3 pt**。

![填充遮住居中描边的内侧，从上到下的外观顺序，米白 2 pt 加深蓝 3 pt](./assets/setup.svg)

3. 点**添加新填充**，设为青绿并拖到最底层。点选该填充行，再选 `效果 > 扭曲和变换 > 变换`。
4. 将**移动**的水平和垂直都设为 **1 pt**，**副本 10**，缩放 **100%**。打开预览，若投影朝上就把垂直值反号。
5. 确认**变换**缩进在青绿填充下，点它就能改厚度。把徽章拖入 `窗口 > 图形样式` 复用整套外观。

![只变换底层填充，每次偏移 1 pt，复制 10 次，始终只有一条可编辑轮廓](./assets/result.svg)
