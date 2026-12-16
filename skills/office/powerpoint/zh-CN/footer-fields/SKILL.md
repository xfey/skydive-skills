---
name: powerpoint-footer-fields
title: "幻灯片编号与缺失的页脚字段"
description: "设置起始编号，逐级排查母版和版式上缺失的日期、编号或页脚。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [页眉和页脚, 幻灯片编号, 日期和时间, 幻灯片母版]
sources:
  - title: "在 PowerPoint 中插入或更改屏幕幻灯片的幻灯片编号、日期或页脚 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/insert-or-change-the-slide-numbers-date-or-footer-for-on-screen-slides-in-powerpoint"
  - title: "为何无法选中并更改页脚中的文本？ | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/why-can-t-i-select-and-change-the-text-in-the-footer"
  - title: "自定义幻灯片母版 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/training/customize-a-slide-master"
---

# 幻灯片编号与缺失的页脚字段

打开`插入 > 页眉和页脚 > 幻灯片`或`插入 > 幻灯片编号`。勾选**幻灯片编号**和**页脚**并输入文字。日期选**自动更新**读取系统日期，选**固定**保留输入值。

1. **应用**只作用于所选页面，**全部应用**作用于整份文稿。**标题幻灯片中不显示**隐藏标题版式上的字段，该页仍参与计数。

2. 让第二页从 1 开始时，在`设计 > 幻灯片大小 > 页面设置`（Windows 为**自定义幻灯片大小**）把**幻灯片编号起始值**设为 0。

![母版 (<#>)，标题幻灯片 (隐藏 · 0)，下一页 (显示 · 1)](./assets/footer-fields.svg)

3. 某个版式缺少编号时，打开`视图 > 幻灯片母版`，在上级母版的**母版版式**中启用**幻灯片编号**，再在该版式上勾选**页脚**。

4. 移动或设置 `<#>` 字段本身的格式。文本框里手输的数字会原样重复。备注和讲义使用页眉和页脚对话框中单独的选项卡。
