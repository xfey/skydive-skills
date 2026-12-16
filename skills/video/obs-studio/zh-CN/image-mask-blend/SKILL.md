---
name: obs-studio-image-mask-blend
title: "图像蒙版、透明通道与混合模式"
description: "指定蒙版通道，保留图像比例，区分透明度遮挡和 RGB 混合。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["图像蒙版/混合", "Alpha 蒙版（颜色通道）", "Alpha 蒙版（Alpha 通道）"]
sources:
  - title: "Image Mask/Blend Filter"
    url: "https://obsproject.com/zh-cn/kb/image-mask-blend-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 图像蒙版、透明通道与混合模式

蒙版决定源的哪些部分进入合成。混合模式则把蒙版图像颜色与源颜色运算。

1. 右击源打开`滤镜`，在`效果滤镜`添加`图像蒙版/混合`。用`路径`指定静态图片，再选择`类型`。

2. 透明 PNG 选`Alpha 蒙版（Alpha 通道）`。不透明区域保留源，全透明区域移除源，中间透明度形成柔边。

3. 不透明灰度图选`Alpha 蒙版（颜色通道）`，`色彩`设白色。白色保留画面，黑色隐藏画面。若读取此图的透明通道，整个矩形都会保留。

![圆形透明通道蒙版保留画面的圆形区域](./assets/diagram.svg)

4. 让蒙版尺寸匹配输入画面。`拉伸图像 (丢弃图像宽高比)`能铺满画面，但宽高比不同时会把圆拉成椭圆。

5. `混合 (正片叠底)`以低于白色的数值压暗图像。`混合 (线性减淡)`提亮，`混合 (减去)`通过减法压暗。用`不透明度`调节作用强度。
