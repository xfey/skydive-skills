---
name: bambu-studio-negative-parts
title: "用负零件制作可调空腔"
description: "切片时仅从父对象减去基础形状或导入的网格。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加负零件", "圆柱体", "加载...", "对象", "切片单盘", "预览"]
sources:
  - title: "Bambu Lab Wiki · 负零件"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/subtract-a-part"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 用负零件制作可调空腔

**准备 → 右键对象 → 添加负零件 → 圆柱体**。自定义闭合切除网格可选**加载...**。

- 展开**对象**选中负零件。**S** 改直径和深度，**R** 调轴向，**M** 定穿入位置。

- 伸出两面形成通孔，终止于内部形成盲孔，完全包在内部则形成封闭空腔。

![负零件范围 / 切片开口](./assets/controls.svg)

- 只在父对象范围内扣除。旁边的独立对象仍可能占据同一空间，需确认负零件归属。

- **切片单盘 → 预览**，从底部逐层看到开口，查看空腔周围的墙。保存项目 3MF 可继续调整负零件。
