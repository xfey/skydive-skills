---
name: figma-focus-inspection
title: "开发模式聚焦视图与交互检查"
description: "在本地预览画框尺寸和变量模式，追踪 Inspect 中的解析值。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [聚焦视图, 开发模式, 响应式检查, 变量模式]
sources:
  - title: "Dev Mode focus view"
    url: "https://help.figma.com/hc/en-us/articles/23919923330455-Dev-Mode-focus-view"
  - title: "Navigate designs in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/15023152204951-Navigate-designs-in-Dev-Mode"
  - title: "Variables in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/27882809912471-Variables-in-Dev-Mode"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 开发模式聚焦视图与交互检查

聚焦视图需要 Organization、Enterprise、Government 或 K–12 Education 的 Full 或 Dev 席位。交互检查只影响个人预览。

- 按 **Shift+D**。悬停在画框上，点状态旁的 **Open in focus view**。设计模式下也能从状态菜单选 **Show in focus view**。编辑者可在设计模式中用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Mark as ready for dev** 将画框标为待开发。

- 输入宽高或拖动画框手柄。调整宽度可查看换行、最小尺寸及约束效果，源文件保持不变。

- 在尺寸不变时通过模式下拉菜单切换变量模式，便于区分模式变化和缩放的影响。

![宽度和主题切换只影响当前聚焦视图](./assets/focus-inspection.svg)

- 选中已绑定的层，在 **Inspect** 点变量引用，查看模式、实际值和别名链。

- 点重置恢复设计尺寸。选 **Inspect on page** 查看周边页面。退出聚焦视图时临时调整会自动清除。
