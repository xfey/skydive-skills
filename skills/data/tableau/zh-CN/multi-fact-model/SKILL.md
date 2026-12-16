---
name: tableau-multi-fact-model
title: "多个基表与共享维度"
description: "借助共享表关联独立事实表，按公共维度对齐度量。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["多事实", "基表", "拼接"]
sources:
  - title: "Tableau · 构建多事实关系数据模型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datasource_mfr_build.htm"
  - title: "Tableau · 关于多事实关系数据模型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datasource_mfr_multiple_base_tables.htm"
---

# 多个基表与共享维度

每个基表都是一棵树的起点。共享维度为不同树的度量提供统一的分组依据。

1. 在**数据源**页放入第一张事实表，再将另一张拖到画布左侧的**新基表**。

2. 把维度表拖到首个基表旁。从第二个基表拖向同一维度表，添加另一条传入关系。

![基表 · 共享表 · 视图](./assets/controls.svg)

3. 分别单击连线，将各自的本地键与共享键配对。若放入两份维度表，模型会形成独立分支。

4. 将共享维度放到**行**，再添加两侧基表的度量。若用某个分支独有的维度，另一侧无关的度量可能在各成员上重复。
