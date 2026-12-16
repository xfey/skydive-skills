---
name: bambu-studio-project-files
title: "3MF 项目与模型导入"
description: "区分项目与模型数据，保留可复用的多盘布局。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: [".3mf", "按项目打开", "仅导入模型数据", "保存项目", "⌘S", "Ctrl+S"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio 3MF 兼容性说明"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/3mf-compatibility"
  - title: "BambuStudio · MainFrame.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/MainFrame.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 3MF 项目与模型导入

将 Studio 的 **.3mf** 拖入**准备**。选**按项目打开**可还原工作区，替换当前项目之前先保存改动。

- **仅导入模型数据**把形状放进当前项目，适合继续使用目标项目的打印机、耗材丝列表和工艺。

- 项目可保留多盘、零件相对位置、涂色、修改器和预设值。STL 只记录三角面，不含 Studio 工艺参数。

![按项目打开 / 仅导入模型数据](./assets/controls.svg)

- **文件 → 保存项目**用 **⌘S**（Windows/Linux 为 **Ctrl+S**）更新可编辑文件。换打印机或喷嘴前用**项目另存为**保留原版。

- .gcode.3mf 打包的是切片任务。另留项目 3MF，才能改几何或为其他机器重新生成路径。
