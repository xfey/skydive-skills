---
name: figma-variable-code-syntax
title: "Variable scope and platform code syntax"
description: "Filter eligible properties with Scope and expose platform-specific variable references in Dev Mode."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [variable scope, code syntax, CSS, Dev Mode]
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

# Variable scope and platform code syntax

**Scope** controls which pickers offer a variable. **Code syntax** controls its representation in code snippets.

- In **Variables**, right-click a number, color or string variable and select **Edit variable → Scope**.

- Clear **Show in all**. For numbers select the intended fields, such as **Gap** and **Padding** for spacing or **Corner radius** for radius. Available scopes depend on the type.

- Choose **Code syntax → Add code syntax → Web**, enter a CSS reference such as `var(--space-md)` and read the preview. **iOS** and **Android** each accept a separate entry.

![Identical numeric values can have separate scopes and code references](./assets/variable-code-syntax.svg)

- Press **=** inside a number field to bind an eligible variable. If a variable is missing, check its type and Scope before changing its value. To test a shared binding across variants, use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select matching layers** before applying it.

- With Dev Mode access press **Shift+D**, select the frame and open **Inspect** with CSS selected. Click the token in the snippet for **Variable details** and the resolved value.
