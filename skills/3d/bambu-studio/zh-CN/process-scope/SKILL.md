---
name: bambu-studio-process-scope
title: "全局工艺与对象覆盖"
description: "设置共享默认值，批量修改对象并追溯局部参数。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["对象", "强度", "墙层数", "稀疏填充密度", "盘参数设置"]
sources:
  - title: "Bambu Lab Wiki · 为多个对象同时设置参数"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/set-parameters-for-selected-objects"
  - title: "Bambu Lab Wiki · 对象列表"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/object-list"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 全局工艺与对象覆盖

**准备 → 工艺 → 全局**设共享切片参数。开启**高级**显示详细控件，按当前喷嘴选择工艺预设。

- 切换到**对象**并选父对象行。此时改**强度 → 墙层数**只针对该对象。未更改的参数仍继承全局值。

- 多选对象行可批量编辑共有参数。展开父对象选零件或修改器，进一步缩小作用范围。

![全局 · 15% / 局部覆盖 · 40%](./assets/controls.svg)

- 局部**稀疏填充密度**设为 40% 后，全局从 15% 改到 20% 时局部仍为 40%。在子项重置该字段可恢复继承。

- 跨盘结果不同时还要看**盘参数设置**中的打印顺序或打印板类型。改变作用范围后重新切片对应盘。
