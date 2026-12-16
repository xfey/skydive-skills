---
name: illustrator-appearance-depth
title: "外观面板：多重描边与单独填充的变换效果"
description: "外观面板控制填充和描边的叠放顺序、边框露出的宽度以及变换效果的作用范围。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [外观, 变换, 多重描边, 多重填充, 图形样式]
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

# 外观面板：多重描边与单独填充的变换效果

面板中越靠上的属性越靠前。一条路径可以同时显示多层边框和偏移副本。

1. **排列描边**　选中闭合路径，按 **Shift+F6** 打开 `窗口 > 外观`，点**添加新描边**。将较宽的居中描边拖到窄描边下方，不透明填充放在两者上方。
2. **计算露边**　填充遮住两条描边的内半侧。4 pt 叠在 10 pt 上时，内圈宽 4 ÷ 2 = **2 pt**，外圈宽 (10 − 4) ÷ 2 = **3 pt**。

![填充遮住居中描边的内侧 · 从上到下的外观顺序 · 米白 2 pt 加深蓝 3 pt](./assets/setup.svg)

3. **指定填充**　点**添加新填充**，将它拖到底部并选中这一行，执行 `效果 > 扭曲和变换 > 变换`。若选中对象层级，整套外观都会重复。
4. **设置位移**　缩放为 100%、旋转为 0° 时，每个轴的总位移等于**移动量 × 副本数**。两轴各移动 1 pt、生成 10 个副本，末份在两轴上各偏移 10 pt。
5. **修改与复用**　点填充下方缩进的**变换**链接修改参数。把对象拖入 `窗口 > 图形样式` 可复用整套外观。`对象 > 扩展外观` 会将效果转为独立图稿。

![只变换底层填充 · 每次偏移 1 pt，复制 10 次 · 始终只有一条可编辑轮廓](./assets/result.svg)
