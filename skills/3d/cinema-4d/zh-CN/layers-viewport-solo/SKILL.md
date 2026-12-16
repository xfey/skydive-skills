---
name: cinema-4d-layers-viewport-solo
title: "层开关、视窗独显与取景"
description: "层可以跨层级组织对象，视窗独显则可跟随当前分支。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["视窗独显", "视窗层级独显", "层管理器", "框显所选"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Viewport Solo Mode"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/52991.html"
  - title: "Cinema 4D 2026 · Layer Manager and Layer Concept"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/11074.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 层开关、视窗独显与取景

层可以跨层级组织对象，视窗独显则可跟随当前分支。

- 按 **⇧F4** 打开层管理器，将对象拖到层上统一管理可见性、锁定和渲染。只分配父对象不会自动分配所有子级。

- 用层的独显列隔离成员。渲染与视窗开关相互独立，锁定后对象仍可见，但无法编辑。

![视窗层级独显 (包括子级) · 层管理器 (⇧F4) · 框显所选 (S)](./assets/controls.svg)

- 临时隔离用 **⇧C → 视窗独显**。打开**视窗层级独显**纳入子级，打开**视窗独显自动**跟随选择。关闭自动后可在固定范围内切换选择，不影响渲染。

- 在视窗按 **S** 框显所选元素，按 **H** 显示全部几何体。在对象管理器按 **S** 则滚动到第一个活动对象。
