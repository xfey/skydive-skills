---
name: photoshop-japanese-airy-tone
title: "日系小清新人像调色"
description: "用 Camera Raw 提亮暗部和橙色肤色，配合曲线把黄绿色背景调成清透的薄荷绿。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [日系小清新, 人像调色, 空气感, Camera Raw, 曲线]
sources:
  - title: "Make color and tonal adjustments in Adobe Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/using/make-color-tonal-adjustments-camera.html"
  - title: "小清新，调出日系小清新色调照片 - 调色效果 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2022/149978.html"
  - title: "在 Photoshop 中使用“曲线调整”"
    url: "https://helpx.adobe.com/cn/photoshop/using/curves-adjustment.html"
  - title: "在 Photoshop 中应用和管理智能滤镜"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/effects-filters/smart-filters/apply-and-manage-smart-filters.html"
---

# 日系小清新人像调色

保留白衣褶皱，提亮发丝暗部。肤色和背景分色处理，避免整张照片一起褪色。

1. 选 `图层 > 智能对象 > 转换为智能对象`。按 **Shift+Cmd+A**（Windows **Shift+Ctrl+A**）打开 `滤镜 > Camera Raw 滤镜`。原片偏暖时，在 **编辑** 中先设 **色温 −5、色调 +3**，这里用的是滤镜的相对值。
2. 试用 **曝光度 +0.35、高光 −35、阴影 +40、黑色色阶 +18**。白衣褶皱消失时，先将高光降至 −55 附近，再考虑加曝光。
3. 在 **颜色混合器 > 混色器** 中切换到 **HSL**。按 **色相 / 饱和度 / 明亮度** 设置 **橙色 +4 / −6 / +16**、**黄色 +20 / −25 / +12**、**绿色 +25 / −30 / +20**。嘴唇发白时把橙色饱和度往 0 拉回。

![分别调整橙色肤色和黄绿色背景的 HSL 参数](./assets/mixer.svg)

4. 点 **确定**，选 `图层 > 新建调整图层 > 曲线`。RGB 按 **输入 → 输出** 设置 **0→12、100→114、210→214**，白场保持 255。切换到 **蓝** 通道，设 **0→7、128→128、255→251**，让暗部微冷，白色略带奶油色。

![RGB 提亮曲线与固定中间调的蓝通道曲线](./assets/curve.svg)

![人像插画调色前后，发丝通透、皮肤提亮、绿叶偏薄荷色](./assets/before-after.png)
