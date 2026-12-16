---
name: sketchup-layout-references
title: "发送到 LayOut 与 SKP 引用"
description: "创建关联视口，刷新模型修改并修复已移动的文件引用。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "发送到 LayOut", "引用", "重新链接"]
sources:
  - title: "SketchUp · Exporting a SketchUp Model to LayOut"
    url: "https://help.sketchup.com/zh-cn/sketchup/sending-sketchup-model-layout"
  - title: "LayOut · Importing a SketchUp Model"
    url: "https://help.sketchup.com/zh-cn/layout/importing-sketchup-model"
  - title: "LayOut · Managing Changes and Updates to SketchUp Files"
    url: "https://help.sketchup.com/zh-cn/layout/managing-model-references"
---

# 发送到 LayOut 与 SKP 引用

在 SketchUp 选**文件 → 发送到 LayOut**，按提示保存 SKP 并选择 LayOut 模板。新图纸上会出现模型视口。

- 已有 LayOut 文档可用**文件 → 插入**选择 SKP。复制视口，可以在同一页展示同一引用模型的多个场景。

- 右键视口 → **用 SketchUp 打开**编辑源模型。在 SketchUp 保存后返回 LayOut。若视图仍是旧版，右键**更新模型引用**。

![发送到 LayOut  ·  单个视口 · 同一 SKP  ·  两个关联视口](./assets/controls.svg)

- **窗口 → 文档设置 → 引用**列出文件名和状态。**更新**刷新已修改的文件，**重新链接**为丢失或改名的引用指定新路径。

- 文档引用的更改会影响所有使用该引用的视口。只换一幅图时，用该视口**SketchUp 模型 → 链接**控件单独替换。

- **取消链接**断开外部关联。**清理**移除未用引用。**渲染**按照当前模型数据和设置重绘视口，模型修订后应先更新引用再渲染。
