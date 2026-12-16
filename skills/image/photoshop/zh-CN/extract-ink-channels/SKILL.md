---
name: photoshop-extract-ink-channels
title: "通道反相提取线稿与纯色填充着色"
description: "把纸面亮度反相成墨迹蒙版，用纯色填充层给线条换色。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [线稿提取, 通道抠图, 去白底, 透明笔触]
sources:
  - title: "在桌面版 Photoshop 中创建 Alpha 通道遮罩 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/create-alpha-channel-masks.html"
  - title: "在 Photoshop 中添加和编辑图层蒙版 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
  - title: "抠图章，五步快速抠出文章上的印章 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145613.html"
---

# 通道反相提取线稿与纯色填充着色

白底深色线稿在 8 位模式下的蒙版不透明度为 **1 − 通道值 / 255**。灰边保留部分透明度，阈值处理会丢掉这些过渡。

1. 打开 `窗口 > 通道`。分别查看红绿蓝，把纸面与墨迹反差最大的通道拖到新建通道图标复制。
2. 单选副本，按 **Cmd+L**（Windows **Ctrl+L**）打开 **色阶**。将输入白场移到背景峰值，黑场移向最深的笔画，保留边缘灰阶过渡。
3. 按 **Cmd+I**（Windows **Ctrl+I**）反相。按住 **Cmd**（Windows **Ctrl**）单击通道缩略图，载入白色笔触。恢复 RGB 复合通道，隐藏额外通道。

![提取线稿，扫描件，反相通道，彩色线条](./assets/diagram.svg)

4. 选 `图层 > 新建填充图层 > 纯色`，指定墨色，隐藏扫描层。选区生成蒙版，浅笔触会保留部分透明度。
5. 在下方垫有色层检查残余纸灰。在蒙版上用黑笔清掉，隐藏测试层后导出透明 PNG。

![蒙版灰度，纸面，浅铅笔线，浓墨](./assets/settings.svg)
