---
name: indesign-parent-pages
title: "主页层级、局部覆盖与分离项目"
description: "让子主页继承版面，单独覆盖属性或彻底断开页面对象与主页的关联。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["主页", "主页面", "基于主页面", "覆盖", "分离"]
sources:
  - title: "关于主页面"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/about-parent-pages.html"
  - title: "创建和应用主页面"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/create-parent-pages.html"
  - title: "管理主页项目"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/create-and-manage-parent-pages/manage-parent-items.html"
---

# 主页层级、局部覆盖与分离项目

**主页**在新版帮助中也称**主页面**（Parent Pages，旧英文名 Master Pages）。文档页面应用一个主页，该主页还可继承上一级主页。

1. **层级**　打开 `窗口 > 页面`，从面板菜单新建主页。将 B 的**基于主页面**设为 A。修改 A 时，未覆盖的属性经 B 传给文档页面。

2. **应用主页**　在面板菜单选“将主页应用于页面”并指定页码范围，也可把主页拖到单页缩览图上。批量应用时先选文档页面，再按住 `⌥`（`Alt`）单击主页。应用 [无] 会移除继承的项目。

![覆盖填色 · 位置仍沿 A → B 继承 · 分离 · 所有属性均独立](./assets/parent-pages.svg)

3. **覆盖**　继承的对象显示虚线边框。用选择工具在文档页面上按 `⌘⇧+单击`（`Ctrl+Shift+单击`）选取允许覆盖的主页项目。改填色后，位置仍随主页更新。移除所选局部优先选项即可恢复继承。

4. **从主页分离**　选择已覆盖项目，在页面面板菜单执行分离。**从主页面分离所有对象**作用于目标跨页上的已覆盖项目。恢复时删除独立副本并重新应用主页。
