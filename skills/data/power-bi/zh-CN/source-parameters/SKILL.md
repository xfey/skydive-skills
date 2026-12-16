---
name: power-bi-source-parameters
title: "数据源参数与连接设置"
description: "切换服务器或文件夹，复用后续转换步骤。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "管理参数", "数据源设置"]
sources:
  - title: "使用参数 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/power-query-query-parameters"
  - title: "在 Power BI Desktop 中获取数据 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/desktop-data-sources"
  - title: "Power BI Desktop 中的动态 M 查询参数 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/desktop-dynamic-m-query-parameters"
---

# 数据源参数与连接设置

普通 Power Query 参数在查询求值时提供值，不会自动生成报表控件。

1. 在 Power Query 编辑器打开**开始 → 管理参数 → 新建参数**。将文本参数命名为 `RootPath`，**当前值**填开发目录。

2. 用**值列表**提供候选目录。默认值用于提示，实际求值读取当前值。

![多个查询共用路径](./assets/controls.svg)

3. 将源步骤改为 `Folder.Files(RootPath)`。相关查询共用此参数，避免只切换部分路径。

4. 改为生产目录并应用。在 Desktop 打开**文件 → 选项和设置 → 数据源设置**，查看新目标的连接和凭据。

5. 若要让报表选择改变受支持的 DirectQuery 请求，需在模型列的**属性 → 高级 → 绑定到参数**中建立绑定。普通导入刷新参数无需绑定。
