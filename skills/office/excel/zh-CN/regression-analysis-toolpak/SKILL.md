---
name: excel-regression-analysis-toolpak
title: "分析工具库：线性回归与残差图"
description: "指定因变量与自变量区域，读取回归系数，检查预测值和残差分布。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [分析工具库, 回归, 系数, 残差]
sources:
  - title: "在 Excel 中加载分析工具库 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/load-the-analysis-toolpak-in-excel"
  - title: "使用分析工具库执行复杂数据分析 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/use-the-analysis-toolpak-to-perform-complex-data-analysis"
  - title: "Regression Analysis in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/regression.html"
---

# 分析工具库：线性回归与残差图

回归工具用一个或多个自变量 X 拟合因变量 Y。示例首行标题为 X、Y，A2:A6 填 1、2、3、4、5，B2:B6 填 13、13、16、17、21。

1. Mac 选 `工具 > Excel 加载项`，勾选 **分析工具库**。Windows 选 `文件 > 选项 > 加载项`，在 **管理** 选 **Excel 加载项**，点 **转到**。

2. 选 `数据 > 数据分析 > 回归`。**Y 值输入区域** 选 B1:B6，**X 值输入区域** 选 A1:A6，勾选 **标志**。
3. 选 **新工作表组**，勾选 **残差** 和 **残差图**，不勾选 **常数为零**，确定。

![残差表示观测点与拟合线的纵向差值](./assets/regression-analysis-toolpak.svg)

4. 读取 **系数**（Coefficients）列中的截距和 X 的系数。回到数据表，本例在 C2 输入 `=10+2*A2`，D2 输入 `=B2-C2`，向下填充。

5. 正残差表示实际观测值高于拟合值。样本较多时观察残差是否弯曲或逐渐发散。源数据变化后重新运行工具。
