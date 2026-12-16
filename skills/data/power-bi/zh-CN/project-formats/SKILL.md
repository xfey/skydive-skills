---
name: power-bi-project-formats
title: "PBIX 文件、PBIT 模板与 PBIP 项目"
description: "选择工作文件、可复用定义或便于 Git 比较的项目目录。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["PBIX", "PBIT", "PBIP", "Git", "TMDL"]
sources:
  - title: "Power BI桌面项目 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/developer/projects/projects-overview"
  - title: "在 Power BI Desktop 中创建和使用报表模板 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-templates"
  - title: "使用 TMDL 视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-tmdl-view"
---

# PBIX 文件、PBIT 模板与 PBIP 项目

扩展名决定 Desktop 如何保存报表、模型和导入数据。

1. 将本地模型保存为 `.pbix` 可得到含导入数据的单一工作文件。实时连接报表仍依赖远程模型。

2. 选**文件 → 导出 → Power BI 模板**生成 `.pbit`。保留查询、模型与布局，不含导入行。已保存的筛选仍可能含具体取值。

![本地导入模型的存储方式](./assets/controls.svg)

3. 打开模板会生成新报表，按提示提供参数和凭据后加载数据。

4. 用**文件 → 另存为**选择 Power BI 项目（`.pbip`）。入口文件指向 `.Report`，本地模型另有同级 `.SemanticModel` 目录。

5. 用 Git 管理时一并保留定义，排除 `.pbi/cache.abf` 和 `.pbi/localSettings.json`。外部编辑后重开 Desktop，转换格式用**另存为**。
