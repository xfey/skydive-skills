---
name: excel-solver-production-mix
title: "规划求解：线性目标、约束条件与整数解"
description: "用 SUMPRODUCT 关联目标与决策变量，设置线性约束、非负下限和整数条件。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [规划求解, 单纯线性规划, SUMPRODUCT, 整数约束]
sources:
  - title: "运用“规划求解”定义并求解问题 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/define-and-solve-a-problem-by-using-solver"
  - title: "在 Excel 中加载规划求解加载项 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/load-the-solver-add-in-in-excel"
  - title: "Solver in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/data-analysis/solver.html"
---

# 规划求解：线性目标、约束条件与整数解

当目标与约束均为线性函数时，使用 **单纯线性规划**。B2:C2 放变量 A 和 B，初值为零。第 3 行填目标系数（30、20），第 4、5 行填约束系数（2、1）和（1、2）。

1. Mac 选 `工具 > Excel 加载项`，勾选 **规划求解加载项**。Windows 选 `文件 > 选项 > 加载项`，在 **管理** 选 **Excel 加载项**，点 **转到** 后勾选。

2. D3 输入 `=SUMPRODUCT($B$2:$C$2,B3:C3)`，向下填到 D5。在 E4:E5 填约束上限 100、80。
3. 点 `数据 > 规划求解`。**设置目标** 选 D3，选 **最大值**，**通过更改可变单元格** 选 B2:C2。

![可行区域与整数最优解](./assets/solver.svg)

4. 逐项点 **添加**。设 `D4:D5 <= E4:E5`、`B2:C2 >= 0`，再将 `B2:C2` 约束为 **整数**。

5. 选择 **单纯线性规划**，点 **求解**。选 **保留规划求解的解** 写入最优解（40、20），或选 **还原初值** 放弃结果。两项约束均达到上限，目标值为 1600。

![SUMPRODUCT 分别计算各项约束和目标值](./assets/solver-production-mix.svg)
