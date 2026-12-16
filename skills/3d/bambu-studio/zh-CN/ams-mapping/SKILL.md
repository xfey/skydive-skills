---
name: bambu-studio-ams-mapping
title: "AMS 同步与发送匹配"
description: "将料槽数据同步至项目，把切片耗材编号映射到实际槽位。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["设备", "选择打印机", "AMS", "从AMS同步材料列表", "同步AMS和喷嘴信息", "切片单盘"]
sources:
  - title: "Bambu Lab Wiki · 在 Bambu Studio 中使用 AMS"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/use-ams-on-bambu-studio"
  - title: "BambuStudio · Plater.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Plater.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# AMS 同步与发送匹配

**设备 → 选择打印机 → AMS**。查看各槽材质和颜色，手动识别的料卷先用编辑图标补全信息。

- 回到**准备**点**从AMS同步材料列表**或**同步AMS和喷嘴信息**。已涂色项目先看哪些预设会被替换。

- 项目编号代表预设与涂色归属，可以不同于实体槽号。更换预设后可能需要重新切片。

![耗材 1 → 槽 3 / 耗材 2 → 槽 1](./assets/controls.svg)

- **切片单盘 → 打印单盘**打开目标打印机匹配界面。上方是项目材料，下方是拟使用的 AMS 槽。

- 点击匹配项可手动选兼容槽。重点核对支撑界面和近似颜色。若实际材质改变，应更新项目预设并重新切片。
