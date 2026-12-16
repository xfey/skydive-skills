---
name: bambu-studio-modifiers
title: "局部填充、墙与速度修改器"
description: "按重叠体积或高度区间覆盖工艺参数。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加修改器", "立方体", "对象", "强度", "稀疏填充密度", "墙层数"]
sources:
  - title: "Bambu Lab Wiki · Studio 修改器操作指南"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/modifier"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 局部填充、墙与速度修改器

**准备 → 右键对象 → 添加修改器 → 立方体**。在**工艺 → 对象**选修改器行，缩放并移动到目标范围。

- 在**强度**中可将**稀疏填充密度**从全局 15% 局部提高到 40%。只有交叠处会生成更密的路径。

- 在修改器上设**墙层数**增加轮廓，或在**速度**中降低所覆盖表面的**外墙**速度。修改器自身不增加实体。

![体积交叠 / 高度范围](./assets/controls.svg)

- 整段 Z 高度可在父对象上右键选**高度范围修改器 → 范围**。以毫米输入上下限，编辑新增区间行。

- 切片后用**走线类型**对比边界两侧的墙与填充。切到**速度**看是否已有其他限速。
