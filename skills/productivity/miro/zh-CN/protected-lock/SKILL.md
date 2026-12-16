---
name: miro-protected-lock
title: "普通锁、保护锁与批量解锁"
description: "区分普通锁与保护锁的解锁权限，判断整板解锁后哪些对象仍受保护。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["普通锁", "保护锁", "批量解锁"]
sources:
  - title: "Locking content on the board"
    url: "https://help.miro.com/hc/en-us/articles/4408887253778-Locking-content-on-the-board"
  - title: "Shortcuts and hotkeys"
    url: "https://help.miro.com/hc/en-us/articles/360017731033-Shortcuts-and-hotkeys"
---

# 普通锁、保护锁与批量解锁

区分普通锁与保护锁的解锁权限，判断整板解锁后哪些对象仍受保护。

1. 选中一个或多个对象 → `Lock`，或在画布选区激活时按 `⇧⌘L`（`Ctrl+Shift+L`）。锁定后无法移动、编辑或删除。

2. 通过团队、项目或邮件获得权限的编辑者可长按挂锁、再次按快捷键或右击 → `Unlock`。访客不能加锁或解锁。

3. 付费版或教育版的白板所有者和共同所有者可先锁定，再点盾牌。`⇧⌘P`（`Ctrl+Shift+P`）切换保护锁。

![普通锁 · 保护锁 · 批量解锁](./assets/diagram.svg)

4. 只有施加保护的那位所有者或共同所有者能解锁。右击空白处 → `Unlock all` 也只会清除自己有权解除的锁。

5. 表格、看板、思维导图、故事地图和泳道内部的单项不能锁定。需要固定整块结构时选中外层容器。
