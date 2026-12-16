---
name: powerpoint-picture-compression
title: "压缩图片、有效分辨率与裁剪数据"
description: "根据显示尺寸选择像素密度，决定是否保留被裁剪的区域。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [压缩图片, 分辨率, PPI, 删除裁剪区域]
sources:
  - title: "Reduce the file size of your PowerPoint presentations | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/reduce-the-file-size-of-your-powerpoint-presentations"
  - title: "在 Office 中裁剪图片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/crop-a-picture-in-office"
  - title: "Compress Pictures in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/picturesandvisuals/2016/compress-pictures.html"
---

# 压缩图片、有效分辨率与裁剪数据

选中位图，打开`图片格式 > 压缩图片`。Mac 也可用`文件 > 压缩图片`，旧版用**减小文件大小**处理整份文件。

1. Mac 在**应用于**中选择所选图片或所有图片。Windows 取消**仅应用于此图片**可处理整份文稿。分辨率预设随版本变化。

2. 有效 PPI = 可见区域原始像素宽度 ÷ 放置宽度（英寸）。宽 6 英寸时，150 ppi 需要 900 像素。选更高预设无法还原缺失像素。

![原图 (1800 px)，压缩图片 (900 px)，裁剪数据 (已删除)](./assets/picture-compression.svg)

3. **删除图片的裁剪区域**丢弃框外数据。还需重新取景时取消勾选。覆盖保存后，降采样和裁剪删除可能无法撤销。

4. Windows 的`文件 > 选项 > 高级 > 图像大小和质量`可选默认分辨率及**不压缩文件中的图像**，影响该文件之后的图片处理。
