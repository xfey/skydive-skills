---
name: fusion-contact-interference
title: "接触集合、干涉体积与截面分析"
description: "通过接触限制运动，计算实体重叠并用临时剖切查看内部。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["接触集合", "干涉", "截面分析"]
sources:
  - title: "Autodesk Fusion · 创建接触集合"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-NEW-CONTACT-SET.htm"
  - title: "Autodesk Fusion · 检测干涉和重合面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-INTERFERENCE.htm"
  - title: "Autodesk Fusion · 创建三维剖视图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-SECTION-ANALYSIS.htm"
---

# 接触集合、干涉体积与截面分析

**装配**控制运动中的接触，**检验**分析当前位置的几何关系。

- 在**装配**中先选**启用接触集合**，再用**新建接触集合**选择相互作用的零部件。在浏览器中抑制集合可暂时取消该组接触。

- **启用所有接触**会检查所有零部件，可能拖慢拖动操作。联接驱动时可将接触限制在实际会相遇的对象对。

![接触与重叠](./assets/controls.svg)

- **检验 → 干涉**可选择实体或零部件。点**计算**读取**体积**。勾选**包含重合面**还会报告重叠体积为零的接触面。参数化模式下该工具只报告干涉。

- **检验 → 截面分析**指定剪切平面、距离与角度。**翻转**切换可见侧。可在浏览器开关已保存的分析，实体仍保持完整。
