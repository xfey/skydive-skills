---
name: power-bi-row-level-security
title: "静态与动态行级安全性"
description: "定义模型角色，模拟用户主体名称并在服务中分配成员。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["行级安全性", "RLS", "管理角色", "以角色身份查看", "USERPRINCIPALNAME"]
sources:
  - title: "Power BI 行级安全性 (RLS) | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/enterprise/service-admin-rls"
  - title: "活动与非活动关系指南 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/relationships-active-inactive"
  - title: "Power BI Desktop 中的行级别安全性 (RLS) 指南 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/rls-guidance"
---

# 静态与动态行级安全性

角色表达式保留结果为真的行，限制沿活动关系传播。

1. 打开**建模 → 管理角色**。创建角色，选择维度表，再选**切换到 DAX 编辑器**。

2. 固定范围可在维度表输入 `[IsPublic] = TRUE()`。维度键应能沿活动关系筛选事实表。

![动态行可见性](./assets/controls.svg)

3. 按所有者授权时，在记录归属的表上输入 `[OwnerUPN] = USERPRINCIPALNAME()`。该列需匹配含域名的登录名。

4. 用**建模 → 以角色身份查看**，选择动态角色并输入其他用户的测试 UPN。若该身份没有匹配行，对应数据应为空。

5. 发布后在语义模型的**安全性**中分配成员。多角色取并集。工作区查看器受 RLS 限制，参与者、成员和管理员不受限。
