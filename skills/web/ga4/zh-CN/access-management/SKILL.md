---
name: ga4-access-management
title: "账号与媒体资源角色及数据限制"
description: "按目标层级授权，排查继承角色与财务指标缺失。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["诊断与管理", "账号访问权限管理 / 媒体资源访问权限管理", "账号与媒体资源角色及数据限制"]
sources:
  - title: "添加、修改和删除 Google Analytics 用户及用户群组"
    url: "https://support.google.com/analytics/answer/9305788?hl=zh-Hans"
  - title: "访问权限和数据限制管理"
    url: "https://support.google.com/analytics/answer/9305587?hl=zh-Hans"
---

# 账号与媒体资源角色及数据限制

**管理 → 账号访问权限管理 / 媒体资源访问权限管理**

1. **管理员**可管理用户。账号级授权覆盖其下媒体资源，也可只选单项媒体资源。点 **+ → 添加用户**，填写对方的 Google 账号邮箱。

2. **编辑者**可管理媒体资源设置，不能管理用户。**营销者**可管理受众群体、事件和关键事件。

3. **分析师**可分享探索。**查看者**可阅读报告、应用比较项并创建个人探索。按实际需要选角色。

![账号 → 继承角色 → 全部媒体资源 · 媒体资源 → 直接角色 → 单项媒体资源 · 实际权限 → 合并授权 → 数据限制](./assets/access-management.svg)

4. 按需设置**无费用指标**或**无收入指标**。选择是否通过邮件通知并点**添加**。已有用户可打开对应行修改直接权限并保存。

5. 查看实际权限，包括账号和用户群组授权。移除媒体资源直接角色后，继承权限仍在。需在授权来源处调整。
