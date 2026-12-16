---
name: tableau-measure-values
title: "度量名称、度量值与共享轴"
description: "构建多度量交叉表，或让多个度量共用一个连续刻度。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["度量名称", "度量值", "混合轴"]
sources:
  - title: "Tableau · 度量值与度量名称"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_understanddatawindow_meavalues.htm"
  - title: "Tableau · 在视图中使用轴和多个度量"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/multiple_measures.htm"
---

# 度量名称、度量值与共享轴

**度量名称**标识各个度量，**度量值**卡列出可单独编辑的聚合。

1. 制作交叉表时，将维度放到**行**，**度量名称**放到**列**，**度量值**放到**文本**。

2. 筛选**度量名称**限定列。拖动**度量值**卡中的胶囊调整顺序，并分别设置聚合方式。

![度量值 · 度量名称 · 共享轴](./assets/controls.svg)

3. 创建混合轴时先放入一个连续度量。把第二个度量直接拖到现有轴上，出现双标尺后松开。

4. 将**度量名称**放到**颜色**区分系列。共享刻度适合同单位度量。若拖到原胶囊旁边则会另建窗格。
