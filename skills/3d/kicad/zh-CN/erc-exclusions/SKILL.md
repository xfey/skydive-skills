---
name: kicad-erc-exclusions
title: "电气规则检查、引脚冲突与排除"
description: "从违规跳到连接点，区分单项排除和工程规则修改。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "电气规则检查", "ERC", "引脚冲突图", "排除此违规"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 电气规则检查"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#erc"
  - title: "KiCad 9.0 · 原理图编辑器 · ERC 配置"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#erc-configuration"
  - title: "KiCad 9.0 · 原理图编辑器 · ERC 违规严重性和管脚冲突映射"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#erc_违规严重性和管脚冲突映射"
---

# 电气规则检查、引脚冲突与排除

在原理图编辑器选择**检查 → 电气规则检查 (ERC) → 运行 ERC**。展开结果查看冲突对象。

- **选中标记**定位引脚、连线或标签。对于看似相连的对象，检查端点是否落在连接栅格上，并高亮网络。

- **原理图配置**中的**引脚冲突图**控制电气类型组合。若引脚类型有误，先从源符号修正，以免改动整行检查。

![冲突标记、引脚类型组合、单项排除](./assets/controls.svg)

- 在结果右键菜单选**排除此违规**可记录单项例外。显示排除项即可查看或恢复。仅删除标记，重新检查时仍会出现。

- **违规严重级别**会影响整个工程中的此类检查。重新运行后保存 ERC 报告，可保留当次结果。
