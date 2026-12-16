---
name: figma-library-handoff
title: "团队库发布与选择性更新"
description: "发布样式变更，在引用文件启用团队库，按资源接受更新并查看生效属性。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [团队库, 文字样式, 发布更新, 开发模式, 设计交付, Dev Mode]
sources:
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Publish a library"
    url: "https://help.figma.com/hc/en-us/articles/360025508373-Publish-a-library"
  - title: "Add or remove a library from a design file"
    url: "https://help.figma.com/hc/en-us/articles/1500008731201-Add-or-remove-a-library-from-a-design-file"
  - title: "Review and accept library updates"
    url: "https://help.figma.com/hc/en-us/articles/360039234193-Review-and-accept-library-updates"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
  - title: "Guide to Dev Mode in Figma"
    url: "https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode-in-Figma"
  - title: "产品设计提效，10 分钟学会 Figma 组件库的搭建和使用 | 人人都是产品经理"
    url: "https://www.woshipm.com/ucd/5564773.html"
---

# 团队库发布与选择性更新

发布后，引用文件可以分别选择接受哪些更新。发布团队库需要相应方案权限。

- 打开 **Typography** 旁的样式选择器，点 **+** 命名并选 **Create style**。修改已有样式用编辑图标。

- 在 **Assets → Libraries → This file → Publish** 查看待发布变更。选择资源、填写发布说明并点 **Publish**。源定义修改后需再次发布。

- 在引用文件打开 **Assets → Libraries**，点目标库的 **Add to file**，再从对应属性的样式选择器应用已发布样式。

![源文件发布，引用文件接受更新](./assets/release.svg)

- **Review library updates → Updates** 列出待更新资源。开启 **Show updates for all pages** 查看全部页面。**Update** 对整个文件更新一项，**Update all** 接受列表全部更新。

- 使用 Full 或 Dev 席位时按 **Shift+D**。选中引用层，将 **Inspect** 切到 **List**，查看实际行高等属性。编辑者可在设计模式下用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Mark as ready for dev** 标记已更新的画框。

![自动高度文字的总高度随行高更新](./assets/inspect.svg)
