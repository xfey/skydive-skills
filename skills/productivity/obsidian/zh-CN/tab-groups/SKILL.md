---
name: obsidian-tab-groups
title: "标签页组、堆叠与独立窗口"
description: "分屏调整组宽，用修饰键指定链接去向，在同一仓库的窗口之间移动标签页。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["左右分屏", "上下分屏", "堆叠标签页", "移动至新窗口"]
sources:
  - title: "Obsidian 帮助 · 标签页"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E6%A0%87%E7%AD%BE%E9%A1%B5.md"
  - title: "Obsidian 帮助 · 弹出窗口"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E5%BC%B9%E5%87%BA%E7%AA%97%E5%8F%A3.md"
---

# 标签页组、堆叠与独立窗口

每个组各有一个活动标签页，堆叠只改变组内的排列方式。

1. 右键单击标签页，选**左右分屏**或**上下分屏**。拖到边缘高亮区可新建组，拖到标签栏则加入该组。拖动分隔线调大小。

2. 点组右上角下箭头，选**堆叠标签页**或**取消堆叠标签页**。右键单击标签页并选**锁定**，之后点击的链接会在其他标签页打开。

![分组边界与标签页重叠方式](./assets/tab-groups.svg)

3. 在阅读视图点击链接时，按住 `⌘`（`Ctrl`）开新标签页，`⌥⌘`（`Ctrl+Alt`）开新组，`⇧⌥⌘`（`Ctrl+Alt+Shift`）开新窗口。源码模式下新开标签页要再按 Shift。

4. 将标签页拖出窗口或选**移动至新窗口**。可将其拖回同一仓库的标签组。关闭仓库时其独立窗口也会关闭。

5. 按 `⌘1–8`（`Ctrl+1–8`）按位置切换，`⌘9`（`Ctrl+9`）跳到末页，`⇧⌘T`（`Ctrl+Shift+T`）重新打开刚关闭的标签页。

6. 要浏览标签页内的历史，在`设置 > 快捷键`查找**返回**和**前进**。可使用或绑定 `⌥⌘←/→`（`Ctrl+Alt+←/→`）。
