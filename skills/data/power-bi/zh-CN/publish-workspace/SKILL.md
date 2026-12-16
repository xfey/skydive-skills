---
name: power-bi-publish-workspace
title: "发布到工作区与替换语义模型"
description: "区分本地模型发布、连接已有模型的报表和服务端刷新。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["发布", "工作区", "语义模型", "Power BI 服务"]
sources:
  - title: "从 Power BI Desktop 发布语义模型和报表 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-upload-desktop-files"
  - title: "Power BI 行级安全性 (RLS) | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/enterprise/service-admin-rls"
  - title: "配置增量刷新和实时数据 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/incremental-refresh-configure"
---

# 发布到工作区与替换语义模型

发布本地模型时，定义和报表一起进入 Power BI 服务工作区。

1. 保存更改并登录 Desktop，在开始功能区点**发布**。搜索目标工作区后点**选择**。

2. 打开生成的报表链接。本地导入文件会创建报表与语义模型，实时连接到已发布模型的报表则复用原模型。

![发布本地模型](./assets/controls.svg)

3. 导入数据需在服务中配置凭据，必要时配置网关。在语义模型上设置刷新，发布后才能持续获取源端新行。

4. 有角色筛选的模型需在模型**安全性**中分配用户。工作区访问权限和模型角色成员身份分别控制访问与可见行。

5. 同名重新发布可能替换模型。在影响提示中查看依赖报表，重命名或删除字段会使依赖它们的视觉对象失效。
