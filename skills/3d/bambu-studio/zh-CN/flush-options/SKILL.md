---
name: bambu-studio-flush-options
title: "冲刷到填充、支撑或指定对象"
description: "让过渡料进入可用路径，判断剩余废料量。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "换料冲刷选项", "冲刷到对象的填充", "冲刷到对象的支撑", "对象", "冲刷到这个对象"]
sources:
  - title: "Bambu Lab Wiki · 减少多色打印时的材料浪费"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/reduce-wasting-during-filament-change"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 冲刷到填充、支撑或指定对象

**准备 → 工艺 → 全局 → 其他 → 换料冲刷选项**。仅在已有合适路径的层上利用部分换色过渡料。

- **冲刷到对象的填充**将混色藏在内部。薄壁或半透明外墙仍可能透出深色，可增加墙层数遮盖。

- **冲刷到对象的支撑**利用合适的支撑路径。需要保证支撑强度或界面分离性能时，避免混入异种材料。

![内部填充 / 牺牲件](./assets/controls.svg)

- 切至**对象**，选允许杂色的牺牲件父对象，在换料冲刷选项中启用**冲刷到这个对象**。外表颜色可能随高度变化。

- 接收件顶面以上的换料无法利用。切片后比较总耗材和冲刷重量，多出的接收件层可能消耗新料。
