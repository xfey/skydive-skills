---
name: after-effects-dropdown-theme-control
title: "下拉菜单控件：索引取值与表达式联动"
description: "将菜单索引映射为文本与 RGBA 颜色，在基本图形中发布同一选择控件。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["下拉菜单控件", "表达式", "主题切换", "基本图形"]
sources:
  - title: "使用表达式在动态图形模板中创建下拉列表"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/motion-graphics/expressions-to-create-dropdown-lists/create_dropdowns_using_expressions.html"
  - title: "用基本图形面板创建动态图形模板"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/motion-graphics/work-with-motion-graphics-templates/creating-motion-graphics-templates.html"
---

# 下拉菜单控件：索引取值与表达式联动

菜单项从 1 编号，数组从 0 开始，因此两段表达式都先减 1。

1. 给文本层添加 `效果 > 表达式控制 > 下拉菜单控件`，将效果命名为 `State`。点 **编辑**，按下方数组顺序定义三个选项。

2. 按住 **Option**（Windows **Alt**）单击 **源文本** 秒表，输入 `["A","B","C"][effect("State")(1).value-1]`。把三个字符串替换为要输出的文本。

![菜单索引、1 • A、2 • B、3 • C](./assets/diagram.svg)

3. 在同层添加 `效果 > 生成 > 填充`。给 **颜色** 输入 `[[1,0.3,0.2,1],[0.2,0.8,1,1],[0.6,1,0.5,1]][effect("State")(1).value-1]`。每一项依次表示红、绿、蓝和 Alpha，按 **0–1** 取值。

4. 在 **菜单** 里切换三项。改名不影响索引，重新排序或插入分隔线会改变对应数组的位置。

5. 在 `窗口 > 基本图形` 把当前合成设为 **主要**。拖入 **菜单** 属性，剪辑师即可同时切换两项内容。
