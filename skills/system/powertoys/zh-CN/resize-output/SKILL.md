---
name: powertoys-resize-output
title: "控制 Image Resizer 输出与元数据"
description: "处理横竖混排的图片，为副本命名并选择保留的文件信息。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["图像缩放器", "方向", "元数据", "编码"]
sources:
  - title: "图像缩放器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/image-resizer"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/imageresizer/ui/Strings/en-us/Resources.resw"
  - title: "ResizeOperation.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/imageresizer/ui/Models/ResizeOperation.cs"
  - title: "Settings.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/imageresizer/ui/Properties/Settings.cs"
---

# 控制 Image Resizer 输出与元数据

处理横竖混排的图片，为副本命名并选择保留的文件信息。

1. 在文件资源管理器中用右键将图片拖到目标文件夹并选择调整大小。若要在原目录生成副本，右键选中项并使用 **Image Resizer**。

2. **忽略图片的方向**会将预设较小的尺寸用于图片短边。横向目标框因此可能变为纵向。

3. 要创建副本就关闭替换原图。移除不影响呈现的元数据会清理附加属性，保留方向等显示信息。

![图片方向 — 短边匹配 → 目录模式 — %2\%1 → 元数据 — 保留方向信息](./assets/diagram.svg)

4. 在 **PowerToys 设置 > Image Resizer > 文件** 中用 `%2\%1` 按预设分目录并保留原名。`%3` 和 `%4` 表示请求的宽高。0.102 版源码将实际宽度传给 `%5`、高度传给 `%6`，与 Learn 表格顺序相反。可选择保留原修改日期。

5. 仅在无法写回源格式时使用**回退编码**。JPEG 质量、PNG 交错和 TIFF 压缩分别作用于相应编码器。
