---
name: premiere-pro-responsive-lower-third
title: "让姓名条底板跟随文字并保护进出动画"
description: "让矩形跟随姓名宽度，保护首尾各十帧动画，并导出可复用的动态图形模板。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["响应式设计", "固定到", "姓名条", "动态图形模板", "基本图形"]
sources:
  - title: "在 Premiere 中创建响应式图形 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/create-responsive-graphics.html"
  - title: "在 Premiere 中保留片头和片尾动画 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/preserve-intro-outro-animations-while-creating-responsive-design-graphics.html"
  - title: "在 Premiere 中使用属性面板为图层添加动画 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
  - title: "在 Premiere 中将图形导出为动态图形模板 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/export-graphic-as-a-motion-graphics-template.html"
---

# 让姓名条底板跟随文字并保护进出动画

短名和长名共用一个图形。从 Premiere 25 开始，原**基本图形**的编辑功能移到了**属性**面板。

1. 按 **T** 输入姓名。在同一图形内画矩形，在**属性**里把矩形层拖到文字层下方。左右各留 24 像素，上下各留 12 像素。
2. 选矩形，在**响应式设计 - 位置 > 固定到**中选姓名层，点亮示意图四边。换成长名查看边距。

![固定四边保持内边距](./assets/before-after.png)

3. 选中图形并取消单层选择。按 **Shift+5** 打开**效果控件**，为**矢量运动 > 位置**设关键帧，前 10 帧从落点左侧 80 像素滑入，最后 10 帧反向滑出。
4. 在**属性**中将**开场持续时间**和**结尾持续时间**各设为 **00:00:00:10**。拖动图形边缘从 3 秒延到 6 秒，只有中间停留段拉长。
5. 只选这一个 Premiere 原生图形，右键选**导出为动态图形模板**，保存 .mogrt。导入的 After Effects 模板无法用此命令重新导出。

![仅中段随时长拉伸](./assets/protected.svg)
