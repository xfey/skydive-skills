---
name: figma-variable-code-syntax
title: "变量作用域与各平台代码语法"
description: "用 Scope 限定可绑定的属性，在 Dev Mode 显示对应平台的变量引用。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [变量作用域, 代码语法, CSS, 开发模式]
sources:
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Variables in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/27882809912471-Variables-in-Dev-Mode"
  - title: "详解｜为做组件，Figma 更新了哪些功能？ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5868812.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 变量作用域与各平台代码语法

**Scope** 决定变量在哪些属性选择器中出现，**Code syntax** 决定变量在代码片段中的写法。

- 在 **Variables** 中右击数值、颜色或字符串变量，选 **Edit variable → Scope**。

- 取消 **Show in all**。数值变量按用途勾选 **Gap**、**Padding** 或 **Corner radius**。可用范围取决于变量类型。

- 选 **Code syntax → Add code syntax → Web**，输入 CSS 引用如 `var(--space-md)` 并查看预览。**iOS** 和 **Android** 可各自设置一条。

![相同数值可使用不同的作用域与代码引用](./assets/variable-code-syntax.svg)

- 点入数值输入框按 **=** 选择可用变量。找不到变量时，先核对类型及 Scope。跨变体测试相同绑定时，先用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Select matching layers** 选中对应图层。

- 有开发模式权限时按 **Shift+D**，选画框，在 **Inspect** 选 CSS。点代码中的令牌，在 **Variable details** 查看实际值。
