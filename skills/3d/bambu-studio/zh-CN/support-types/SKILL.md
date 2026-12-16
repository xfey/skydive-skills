---
name: bambu-studio-support-types
title: "普通与树状支撑的自动识别"
description: "选择支撑形态、悬空阈值与允许的起始位置。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["支撑", "开启支撑", "类型", "普通(自动)", "树状(自动)", "阈值角度"]
sources:
  - title: "Bambu Lab Wiki · 支撑耗材与支撑功能的介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/support"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 普通与树状支撑的自动识别

**准备 → 工艺 → 支撑 → 开启支撑 → 类型**。**普通(自动)**在识别出的悬空面下生成区域，**树状(自动)**用分支连接接触点。

- 宽平顶面可用普通支撑，分散孤岛及曲面可用树状。凹槽内要留意支撑能否取出。

- **阈值角度**相对水平面计算。向下的 25° 斜面在 30° 阈值下会入选。增大阈值通常覆盖更多面。

![普通 · 网格 / 树状 · 分支](./assets/controls.svg)

- **普通(手动)**与**树状(手动)**依靠绘制等强制区域。自动模式中可通过绘制补充或屏蔽自动识别结果。

- **仅在打印板生成**排除从模型表面起支撑的路径。切片后检查无法从板面到达的腔内悬空区。
