---
name: bambu-studio-scarf-seams
title: "斜拼接缝的斜坡与角点选择"
description: "按材料设置斜坡形状，由工艺控制应用位置。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["耗材丝", "耗材丝设置", "材料斜拼接缝参数", "斜拼接缝类型", "轮廓", "轮廓和孔"]
sources:
  - title: "Bambu Lab Wiki · 接缝设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/Seam"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 斜拼接缝的斜坡与角点选择

**准备 → 耗材丝 → 编辑图标 → 耗材丝设置 → 耗材丝 → 材料斜拼接缝参数**。在支持的预设中选择该材料的**斜拼接缝类型**。

- **轮廓**针对外圈，**轮廓和孔**也包含内边界。斜拼用逐渐变化的两段路径交叠形成接头。

- **斜拼接缝起始高度**决定起坡高度，**斜拼接缝长度**决定过渡沿轮廓延伸多远。长度为 0 时关闭效果。

![直接起止 / 斜坡交叠](./assets/controls.svg)

- 在**工艺 → 质量 → 接缝**中，**智能应用斜拼接缝**针对没有合适锐角隐藏常规缝的平滑轮廓使用斜拼。

- **斜拼段数**控制斜坡细分。用预览底部滑块查看目标圈，区分斜坡过渡与单纯移动接缝。
