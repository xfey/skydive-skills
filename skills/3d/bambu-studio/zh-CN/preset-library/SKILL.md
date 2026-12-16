---
name: bambu-studio-preset-library
title: "用户预设与项目参数"
description: "区分机器、材料、工艺预设副本与 3MF 内嵌参数。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["打印机", "编辑预设", "用户预设", "保存预设"]
sources:
  - title: "Bambu Lab Wiki · 如何创建自定义预设"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/preset"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 用户预设与项目参数

**准备 → 打印机**决定可用工艺与材料。先选实际喷嘴直径，再点对应条目旁的**编辑预设**。

- 复制材料时编辑兼容耗材的温度、流量或冷却。点磁盘图标命名**用户预设**，原系统配置仍可用。

- 复用工艺时切到**工艺 → 全局**，修改质量、强度或支撑，在工艺选择器旁点**保存预设**。

![系统配置 → 用户副本 / 项目 · 三类配置](./assets/controls.svg)

- 打开 3MF 可能带入本机列表中没有的项目参数。保存为具名用户副本，其他项目才能选用。

- 换打印机后预设消失，检查口径和兼容性筛选。局部零件覆盖与布局仍要通过保存项目保留。
