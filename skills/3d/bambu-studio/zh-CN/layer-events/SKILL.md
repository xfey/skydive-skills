---
name: bambu-studio-layer-events
title: "按层暂停与更换耗材丝"
description: "在指定层开始之前插入人工操作或自动换料。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["切片单盘", "预览", "右侧 Z 滑块", "添加暂停打印", "更换耗材丝", "删除暂停"]
sources:
  - title: "Bambu Lab Wiki · 查看切片信息"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · IMSlider.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/IMSlider.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 按层暂停与更换耗材丝

**切片单盘 → 预览 → 右侧 Z 滑块**。把上端滑块移到事件之后要打印的第一层，右键点 **+** 打开层菜单。

- **添加暂停打印**在该层开始时停下。若第 31 层开始封顶，要嵌磁铁就先看第 30 层槽口，再在 31 层加暂停。

- 暂停时将嵌件放到下一层路径下方，或通过打印机进退料控件手动换料。确认路径畅通后继续。

![封顶前暂停 / 新色首层换料](./assets/controls.svg)

- 自动按层换料需在准备页添加目标耗材，重新切片，选**更换耗材丝**及编号。为兼容供料系统匹配两种耗材。

- 用**删除暂停**或编辑原标记修正层号。按提示重新切片，输出前检查标记和**耗材丝**颜色。
