---
name: illustrator-live-paint-gaps
title: "用实时上色封住线稿缺口"
description: "识别微小断口，分区上色，并把临时封口转成实际路径。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [实时上色, 间隙选项, 实时上色工具, 线稿]
sources:
  - title: "创建实时上色组"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/create-live-paint-groups.html"
  - title: "使用实时上色桶工具上色"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/paint-with-the-live-paint-bucket-tool.html"
  - title: "查找并关闭实时上色组中的间隙"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/find-and-close-gaps-in-live-paint-groups.html"
---

# 用实时上色封住线稿缺口

画彩窗时可以直接用交叉线段分区，各个玻璃面无需单独闭合。

1. 选中外框和所有分隔线，执行 `对象 > 实时上色 > 建立`。用**实时上色桶工具（K）**悬停，若两块玻璃同时高亮，说明中间有缺口。
2. 选 `视图 > 显示实时上色间隙`。选中实时上色组，在 `对象 > 实时上色 > 间隙选项` 中开启**间隙检测**。

![定位没有接上的分隔线，两块区域串色，缺口位于上方交点](./assets/setup.svg)

3. 将**上色停止在**设为**小间隙**。仍漏色就用**自定义间隙**，数值略大于断口宽度即可。过大会封住有意留下的开口。
4. 按 **K**，用方向键切换色板。单击一个面填色，或拖过几个面连续填入同一种颜色。
5. 在**间隙选项**中点**用路径封闭间隙**，补上无颜色的真实边线。需要独立色块时，在副本上选 `对象 > 实时上色 > 扩展`。

![控制上色边界，补齐短缺口，各块玻璃独立填色](./assets/result.svg)
