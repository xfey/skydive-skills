---
name: kicad-drc-unconnected
title: "设计规则检查、未连接项目与原理图一致性"
description: "区分布局违规、缺失走线与原理图不一致。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "设计规则检查", "DRC", "未连接项目", "原理图一致性检验"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 设计规则检查"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#design-rule-checking"
  - title: "KiCad 9.0 · PCB 编辑器 · DRC 配置"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#drc_configuration"
  - title: "KiCad 9.0 · PCB 编辑器 · 原理图一致性检验"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#schematic_parity_drc_checks"
---

# 设计规则检查、未连接项目与原理图一致性

在 PCB 编辑器打开**检查 → 设计规则检查**。启用重填填充区，在工程中还可启用原理图一致性检验。单击**运行 DRC**。

- **违规**列出间距、线宽、板框等问题。展开条目，选择其中一个对象定位相关几何形状。

- 即使隐藏飞线，**未连接项目**仍会列出缺失的电气路径。检查两端、换层位置和已填充铜箔。

![规则限制、缺失走线、原理图一致性](./assets/controls.svg)

- **原理图一致性检验**比较封装与网络分配。先判断应以哪一端为准，再用 **F8** 更新电路板。

- **排除此违规**记录单项例外。在结果中显示排除项可复查或恢复。修改后重新运行再保存报告。
