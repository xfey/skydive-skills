---
name: fusion-configuration-table
title: "配置表行、特征抑制与材料主题"
description: "在一个配置设计中分别控制尺寸、模型特征与显示特性。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["配置表", "抑制", "可见性", "物理材料"]
sources:
  - title: "Autodesk Fusion · 创建已配置的设计"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Configurations/files/CFG-CREATE-CONVERT-CD.htm"
  - title: "Autodesk Fusion · 配置表"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Configurations/files/CFG-CONFIGURATIONS.htm"
  - title: "Autodesk Fusion · 可配置的方面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Configurations/files/CFG-CONFIGURABLE-ASPECTS.htm"
  - title: "Autodesk Fusion · 配置用户参数"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Configurations/files/CFG-USER-PARAMETERS.htm"
  - title: "Autodesk Fusion · 配置物理材料"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Configurations/files/CFG-PHYSICAL-MATERIAL.htm"
---

# 配置表行、特征抑制与材料主题

打开**设计 → 配置**，**配置表**中每一行代表一个变体，每一列对应一个已配置的方面。

- 用**添加配置**增加行。点**添加参数**，在用户参数旁勾选**已配置**。单击时间轴中亮显的特征可选择单个特征参数。

- 选中特征的**抑制**选项可从指定配置中去掉它生成的几何形状。抑制上游特征也会影响依赖它的操作。

![同一实体的两种配置](./assets/controls.svg)

- 在浏览器中选对象配置**可见性**。隐藏的实体仍然存在。**物理材料**影响质量特性，**外观**控制表面视觉效果。

- 给各行指定物理材料主题可复用一组材料分配。双击配置名称可激活该行并更新画布。
