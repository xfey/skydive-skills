---
name: indesign-object-styles
title: "对象样式中的尺寸、适合、环绕与效果"
description: "指定可复用样式控制的框架属性，保留需要单独设置的项目。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["对象样式", "大小和位置", "框架适合选项", "清除优先选项"]
sources:
  - title: "创建、导入和应用对象样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-object-styles/define-and-apply-object-styles.html"
  - title: "移除覆盖或断开对象样式关联"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-object-styles/clear-object-style-overrides.html"
  - title: "使对象适合其框架"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/fit-object-to-frame.html"
  - title: "应用不透明度和透明度效果"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/advanced-color-techniques/apply-opacity-and-transparency-effects.html"
---

# 对象样式中的尺寸、适合、环绕与效果

对象样式可分别统一外观与几何属性。被忽略的属性保留对象自身的设置。

1. **定义**　选择框架，在 `窗口 > 样式 > 对象样式` 面板新建对象样式。用基于继承共用设置。检查每类属性的状态，忽略会保留原值，明确关闭则可能移除已有功能。

2. **大小和位置**　可单独固定宽、高或同时固定两者。先确定参考点，再指定 X 或 Y。只统一尺寸时忽略位置，以保留各对象在页面上的坐标。

![仅宽度 · 高度和位置分别保留 · 宽度和高度 · 尺寸统一 · 位置独立](./assets/object-styles.svg)

3. **框架行为**　在框架适合选项中指定适合方式、对齐基准和自动适合。设置框架的文本环绕偏移。在效果中先指定目标，再设不透明度或阴影。

4. **优先选项**　应用样式后，清除优先选项可还原样式已定义的属性。**清除非样式定义属性**会重置定义范围外的值。断开与样式的链接可固定当前设置。
