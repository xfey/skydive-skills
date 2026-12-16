---
name: macos-preview-adjust-color
title: "直方图色阶与颜色调整"
description: "设定黑场、中间调与白场，再微调色彩和细节。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["调整颜色", "自动色阶", "曝光", "全部还原"]
sources:
  - title: "给图像添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1501/mac"
  - title: "复原 PDF 和图像的更改 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvwf4697c5a/mac"
---

# 直方图色阶与颜色调整

设定黑场、中间调与白场，再微调色彩和细节。

1. `工具 > 调整颜色`（`⌥⌘C`）显示直方图，从左侧阴影过渡到右侧高光。点按**自动色阶**设置初始范围。

2. 向内拖移黑白控制柄，靠近数据开始明显聚集的位置。过度深入峰值会损失暗部或亮部细节。拖移中间控制柄重新分配中间调。

3. **曝光**改变整体亮度，**对比度**拉开明暗差距。用**高光**和**阴影**分别调整亮部和暗部。

![黑场 · 阴影  /  中间点 · 中间调  /  白场 · 高光](./assets/diagram.svg)

4. **色温**控制冷暖，**色调**平衡绿色与洋红色。先校正中性区域，再提高**饱和度**。

5. 用**棕褐色**增加褐色调。按 `⌘0` 以实际大小查看**锐度**，边缘出现光晕时降低锐度。

6. 点按**全部还原**清除面板调整。若已有历史版本，可用`文件 > 复原到 > 浏览所有版本`找回先前保存的状态。
