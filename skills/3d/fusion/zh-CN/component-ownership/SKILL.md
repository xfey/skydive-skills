---
name: fusion-component-ownership
title: "激活零部件、实体归属与独立副本"
description: "控制草图和实体归属，并决定复制后的实例是否共享编辑。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["实体", "激活零部件", "深层粘贴"]
sources:
  - title: "Autodesk Fusion · 实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-C1AB4941-D7AD-4D27-A035-2FA9208635B6.htm"
  - title: "Autodesk Fusion · 创建新零部件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-5966BF6B-4135-49B3-B5BF-29A6577C9E72.htm"
  - title: "Autodesk Fusion · 激活部件中的零部件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-C652E02F-0070-4DA0-A3E7-02BA9541D5A1.htm"
  - title: "Autodesk Fusion · 复制和重用零部件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-9EDE876B-6A97-47E9-AB87-F27ADFFDCEE9.htm"
  - title: "Autodesk Fusion · 在部件中启用建模"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-ENABLE-MODELING.htm"
---

# 激活零部件、实体归属与独立副本

实体是零部件内的几何形状。零部件有自己的局部原点，可参与装配关系。

- 在混合设计中用**装配 → 新建零部件**指定父对象。已有实体可右键选**从实体创建零部件**。早先的草图仍归原对象所有。

- 绘制草图前点浏览器中的**激活零部件**单选按钮。时间轴只显示相关特征。激活根零部件可恢复完整历史。

![定义与实例](./assets/controls.svg)

- 复制内部零部件，右键单击目标父对象。**粘贴**增加共享几何形状的实例，**深层粘贴**生成可单独编辑的独立定义。

- 在部件设计中，外部零部件使用**在位编辑**。需要内部建模时，用**实用工具 → 建模工具**显示建模选项卡。
