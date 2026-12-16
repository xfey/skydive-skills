---
name: logic-pro-bounce-in-place
title: "原位并轨的源片段、文件与尾音"
description: "在原位置渲染片段，控制源片段静音、自动化与可见的尾音长度。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["原位并轨", "片段", "效果尾音"]
sources:
  - title: "Apple · Logic Pro · 原位并轨片段"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8ae5826e/mac"
  - title: "Apple · Logic Pro · 原位并轨一个轨道"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8aa3b784/mac"
---

# 原位并轨的源片段、文件与尾音

原位并轨在源位置创建可编辑音频，生成文件可以比可见片段更长。

1. 选择片段按 **⌃B**（`文件 > 并轨 > 片段原位并轨`）。整轨使用 **⌃⌘B**（轨道原位并轨）。

2. 片段并轨时选“新轨道”和“源 > 静音”，可保留可编辑原件又避免重叠发声。“保留”让原件继续发声，“删除”移除源片段。

3. 多选时如有“目标文件”菜单，可合为一个文件、按轨道或按片段分开。需要乐器的额外返回时勾选包括乐器多输出。

![文件长度与可见片段](./assets/diagram.svg)

4. “旁通效果插件”略过插入效果。“包括音量/声像自动化”将相应变化写入音频。关闭正常化可保留电平关系。

5. “将效果尾音添加到文件”渲染衰减，“将效果尾音添加到片段”在时间轴显示它。只启用前者时，以后可拉长片段露出尾音。
