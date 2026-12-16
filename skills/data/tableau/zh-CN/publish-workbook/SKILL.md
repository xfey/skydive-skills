---
name: tableau-publish-workbook
title: "将工作簿发布到 Tableau Server 或 Cloud"
description: "发布时设置项目、工作表可见性、连接管理方式和刷新行为。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["发布工作簿", "身份验证", "刷新", "权限"]
sources:
  - title: "Tableau · 用于发布工作簿的全面步骤"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/publish_workbooks_howto.htm"
  - title: "Tableau · 发布数据源"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/publish_datasources.htm"
  - title: "Tableau · 设置凭据以访问您发布的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/publishing_sharing_authentication.htm"
  - title: "Tableau · 发布工作簿时计划数据提取刷新"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/publish_workbooks_schedules.htm"
---

# 将工作簿发布到 Tableau Server 或 Cloud

发布工作簿生成托管视图，单独发布的数据源可供多个工作簿共用。

1. 选**服务器 → 发布工作簿**，登录目标 Server 或 Cloud 站点，选择项目并填写工作簿名。查看继承的项目权限。

2. 在**工作表**中选可见工作表并决定是否显示标签。可用时选**预览设备布局**。需携带本地依赖时选**包括外部文件**。

![工作簿 · 已发布数据源 · 刷新](./assets/controls.svg)

3. 打开**数据源 → 编辑**选择嵌入或单独发布数据源。根据连接身份选择提示查看者提供凭据或嵌入身份验证信息。

4. 计划刷新数据提取时，在支持的连接上选**嵌入密码**或**允许刷新访问权限**。单击**发布**并在站点设置计划。Cloud 访问专用网络数据时可能需要 Bridge。
