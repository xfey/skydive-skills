---
name: figma-move-library-components
title: "已发布组件的跨库迁移与关联保留"
description: "通过 Move to this file 保留已有实例关联，区分迁移与发布独立副本。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [团队库, 迁移组件, 组件依赖, 发布]
sources:
  - title: "Move published components"
    url: "https://help.figma.com/hc/en-us/articles/4404848314647-Move-published-components"
  - title: "Review and accept library updates"
    url: "https://help.figma.com/hc/en-us/articles/360039234193-Review-and-accept-library-updates"
  - title: "什么？！你还不会搭建Figma设计组件库？ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6044611.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 已发布组件的跨库迁移与关联保留

需要两个库的发布权限。目标文件的发布选项决定已有实例后续关联的主组件。

- 在源库找到主组件集。先发布要一起迁移的隐藏依赖。选中完整组件集及需要搬走的嵌套主组件。

- 按 **Cmd+X**（Windows **Ctrl+X**）剪切，在目标文件取消选区，用 **Cmd+V**（Windows **Ctrl+V**）粘贴。复制会生成独立资源。

- 先保留变体原貌。在目标文件打开 **Libraries → This file → Publish**，逐项选择 **Move to this file**。

![组件集移入新库，业务实例继续关联原组件](./assets/move-library-components.svg)

- **Publish as a copy** 会另建一套组件。核对迁移选项后点 **Publish**。已发布的迁移无法用撤销或恢复版本回退。

- 在使用该库的文件打开 **Libraries → Updates**，接受迁移更新。对实例执行 **Go to main component**，即可定位到目标库。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Select all with same instance** 检查本页同源实例。
