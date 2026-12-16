---
name: kicad-jobsets
title: "作业集、目标与重复生成输出"
description: "保存制造作业，为文件夹或归档分别选择输出子集。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["工程管理器", "作业集", ".kicad_jobset", "目标", "生成所有目标"]
sources:
  - title: "KiCad 9.0 · 工程管理器 · 作业集"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#jobsets"
  - title: "KiCad 9.0 · 工程管理器 · 定义作业"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#defining_jobs"
  - title: "KiCad 9.0 · 工程管理器 · 定义作业集目标"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#jobset-destinations"
---

# 作业集、目标与重复生成输出

在 KiCad 9 工程管理器选择**文件 → 新建作业集文件**。将 `.kicad_jobset` 保存到工程目录即可在工程树中显示。

- 在**作业**列表用加号添加输出或检查。逐项设置层、格式与文件名，路径相对于目标根目录。

- **目标**分别选择要运行的作业。文件夹保留独立文件，归档生成 ZIP。新目标默认包含所有作业。

![输出作业、作业子集、目标位置](./assets/controls.svg)

- **生成**运行一个目标，**生成所有目标**运行整组。打开失败目标的运行日志定位出错作业。

- **保存作业集**保留这些定义。KiCad 8 需分别打开各输出窗口。Gerber 的 `.gbrjob` 只描述光绘文件集，不能执行作业。
