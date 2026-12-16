---
name: bambu-studio-bed-type
title: "打印板类型与温度对应"
description: "按实际工作面选择耗材温度行与单盘覆盖值。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["打印机", "打印板类型", "低温打印板", "工程材料打印板", "增稳低温打印板", "纹理PEI打印板"]
sources:
  - title: "Bambu Lab Wiki · 拓竹打印板介绍"
    url: "https://wiki.bambulab.com/zh/filament-acc/acc/plates"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 打印板类型与温度对应

**准备 → 打印机 → 打印板类型**指定切片用的表面。双面板以朝向喷嘴的一面为准。

- **低温打印板**和**工程材料打印板**对应不同温度。支持的机型还会单列**增稳低温打印板**。

- 纹理涂层选**纹理PEI打印板**，对应光面板选**光面PEI打印板 / 高温打印板**。底面会留下板面纹理。

![光面 / 纹理面](./assets/controls.svg)

- 打开耗材预设，查看对应行首层和其他层温度。不支持的板材行填 0 表示不兼容。

- 检查各盘的**盘参数设置**。项目原先使用其他板时，选**跟随全局打印板类型**恢复继承。
