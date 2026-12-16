---
name: obsidian-bases-cards
title: "数据库卡片、封面适配与列表布局"
description: "选择封面来源与裁剪方式，调整网格密度，用紧凑列表展示同一批文件。"
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据库", "卡片", "图像属性", "图像适配"]
sources:
  - title: "Obsidian 帮助 · 卡片视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%B8%83%E5%B1%80/%E5%8D%A1%E7%89%87%E8%A7%86%E5%9B%BE.md"
  - title: "Obsidian 帮助 · 列表视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%B8%83%E5%B1%80/%E5%88%97%E8%A1%A8%E8%A7%86%E5%9B%BE.md"
  - title: "Obsidian 帮助 · 视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E8%A7%86%E5%9B%BE.md"
---

# 数据库卡片、封面适配与列表布局

卡片以网格显示文件。添加另一个视图即可用其他形式呈现相同文件。

1. 启用`设置 > 核心插件 > 数据库`。打开数据库，点视图名并选**添加视图**。右键单击视图名，选择`布局 > 卡片`。

2. **卡片大小**控制宽度，**图像属性**决定封面来源。可用加引号的附件链接 `"[[image.jpg]]"`、图片网址或十六进制颜色值。

![宽图放进正方形卡片的效果](./assets/bases-cards.svg)

3. 在**图像适配**中，**裁剪覆盖 (cover)**填满画框并裁掉溢出区域，**完整包含 (contain)**保留全部边缘。**图像宽高比**默认为 1∶1，决定画框高度。

4. 从 1.10 起可新增**列表**布局。在**项目符号**选择无序或有序列表，用**属性缩进显示**和**属性分隔符**安排其他字段。
