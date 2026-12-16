---
name: fusion-modeling-modes
title: "参数化历史、直接建模与基础特征"
description: "记录后续建模步骤、在单个历史步骤内直接编辑，或移除参数化历史。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["捕获设计历史", "直接建模", "基础特征"]
sources:
  - title: "Autodesk Fusion · 将设计切换到参数化建模模式"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Designs/files/ASM-CAPTURE-DESIGN-HISTORY.htm"
  - title: "Autodesk Fusion · 将设计切换到直接建模模式"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Designs/files/ASM-DO-NOT-CAPTURE-DESIGN-HISTORY.htm"
  - title: "Autodesk Fusion · 创建基础特征"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-CREATE-BASE-FEATURE.htm"
  - title: "Autodesk Fusion · 调整新设计的“设计历史”首选项"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Designs/files/ASM-DESIGN-HISTORY-PREFERENCE.htm"
  - title: "Autodesk Fusion · 检测干涉和重合面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-INTERFERENCE.htm"
---

# 参数化历史、直接建模与基础特征

右键单击**浏览器**中的根零部件可切换建模模式。参数化模式为整个设计启用**捕获设计历史**。

- 选**更改为参数化建模模式**可建立时间轴。现有几何图元作为基础几何图元进入时间轴，后续草图和操作各有可编辑的条目。

- **更改为直接建模模式 → 删除参数化历史**保留当前形状并丢弃参数化步骤。切回参数化模式无法还原这些步骤。

![时间轴记录的内容](./assets/controls.svg)

- 局部直接编辑可用**设计 → 实体 → 创建 → 创建基础特征**。在其中编辑面或实体，再点**完成基础特征**恢复历史记录。

- 重新编辑基础特征可整体修改其中的几何形状。新文档的默认行为由**首选项 → 设计 → 默认建模模式**决定。
