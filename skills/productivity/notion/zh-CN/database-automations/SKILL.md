---
name: notion-database-automations
title: "数据库自动化触发条件与操作范围"
description: "自动化根据数据库事件判断是否执行，对触发页或其他记录运行一组操作。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["页面已添加", "编辑属性", "发送通知给"]
sources:
  - title: "数据库自动化"
    url: "https://www.notion.com/zh-cn/help/database-automations"
  - title: "数据库按钮"
    url: "https://www.notion.com/zh-cn/help/database-buttons"
---

# 数据库自动化触发条件与操作范围

自动化根据数据库事件判断是否执行，对触发页或其他记录运行一组操作。

1. 在付费方案中以全部权限选择 `⚡ → 新建自动化 → 新建触发器`。新建记录选 `页面已添加`，修改记录选 `属性已编辑` 并指定 `设置为` 等条件。

2. 备选条件用 `任一条件满足时`。若选 `所有条件均满足时`，多个 `已编辑` 事件需在约三秒内发生。

3. 用 `新建操作 → 编辑属性` 修改触发页，`添加页面到` 新建记录，`编辑页面在` 更新筛选出的目标。

![页面已添加 — 触发页 · 编辑属性 — 当前记录 · 发送通知给 — 接收人](./assets/diagram.svg)

4. 追加 `发送通知给`，在消息中用 `@` 引用触发页属性。点击 `创建`。周期触发器须单独使用，且不支持 `编辑属性`。

5. 按钮造成的变更可以触发自动化。其他自动化或重复模板创建的页面无法再次触发自动化，相互依赖的步骤可放在同一流程。
