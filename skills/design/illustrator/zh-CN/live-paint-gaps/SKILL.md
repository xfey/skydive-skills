---
name: illustrator-live-paint-gaps
title: "实时上色：间隙检测、面填色与路径封闭"
description: "实时上色的间隙选项控制上色边界，并可将临时封口转为实际路径。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [实时上色, 间隙选项, 实时上色桶, 面]
sources:
  - title: "创建实时上色组"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/create-live-paint-groups.html"
  - title: "使用实时上色桶工具上色"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/paint-with-the-live-paint-bucket-tool.html"
  - title: "查找并关闭实时上色组中的间隙"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/find-and-close-gaps-in-live-paint-groups.html"
---

# 实时上色：间隙检测、面填色与路径封闭

面是实时上色组中由边缘围出的区域。微小开口就能使两个区域连通。

1. **建立**　选中路径，执行 `对象 > 实时上色 > 建立`。用**实时上色桶工具**（**K**）悬停。若分隔线两侧一起高亮，说明两侧仍然连通。
2. **定位开口**　在 `对象 > 实时上色 > 间隙选项` 开启**间隙检测**。执行 `视图 > 显示实时上色间隙` 查看当前设置识别出的开口。

![定位没有接上的分隔线 · 两块区域串色 · 缺口位于上方交点](./assets/setup.svg)

3. **设置容差**　从**上色停止在 > 小间隙**开始。将**自定义间隙**设为略大于要封闭的缺口宽度。阈值过大会封住有意保留的开口。
4. **面填色**　按 **K**，用方向键切换色板。单击一个面填色，或拖过多个面连续填入同色。
5. **固定边界**　仅检测间隙时原路径保持开放。**用路径封闭间隙**会添加无颜色的边。`对象 > 实时上色 > 扩展` 将组转成独立的填充与描边。

![间隙检测与面填色 · 补齐短缺口 · 各个面独立填色](./assets/result.svg)
