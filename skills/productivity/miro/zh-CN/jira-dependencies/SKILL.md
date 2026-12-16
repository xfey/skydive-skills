---
name: miro-jira-dependencies
title: "Jira 依赖草稿与同步关系"
description: "区分只保存在白板上的依赖提案和已写入 Jira 的事项链接。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Jira 依赖", "白板草稿", "写入 Jira", "筛选关系"]
sources:
  - title: "Dependencies for Jira"
    url: "https://help.miro.com/hc/en-us/articles/10649083010834-Dependencies-for-Jira"
  - title: "Jira Cards"
    url: "https://help.miro.com/hc/en-us/articles/360017572434-Jira-Cards"
---

# Jira 依赖草稿与同步关系

区分只保存在白板上的依赖提案和已写入 Jira 的事项链接。

1. 商务版或企业版打开 `Tools, Media and Integrations → Dependencies`。面板会显示画布或 Planner 上 Jira 卡片间的依赖线。

2. 点 `New dependency → First card` 搜索事项，选当前 Jira 实例支持的 `Dependency type`，再选 `Second card`。

3. 选 `blocks` 时阻塞方放在前面。`Save draft` 只在 Miro 存为虚线草稿。`Save to Jira` 写入事项链接并显示实线，颜色区分关系类型。

![白板草稿 · 写入 Jira · 筛选关系](./assets/diagram.svg)

4. 打开 `Filter` 按 `Dependency type` 和 `Sync status` 筛选。`Show lines → Always` 显示所有有效关系，`On selection` 仅显示与选择相关的关系。

5. 点草稿旁的编辑图标可在发布前换任一端卡片或关系类型。关闭面板只隐藏叠加线，Jira 关系仍在。
