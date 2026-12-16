---
name: acrobat-layer-states
title: "PDF 图层的可见性、打印状态与拼合"
description: "区分临时显隐、保存的显示规则以及永久合并图层。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["图层属性", "可见性", "合并图层", "拼合图层"]
sources:
  - title: "编辑图层属性"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/pdf-layers/layer-properties.html"
  - title: "合并和拼合图层"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/pdf-layers/merge-layers.html"
---

# PDF 图层的可见性、打印状态与拼合

区分临时显隐、保存的显示规则以及永久合并图层。

1. 选`视图 > 显示/隐藏 > 侧面板 > 图层`（Windows 从**菜单**进入）。点眼睛试验组合。要保存显示规则，选该层的**选项 > 图层属性**。

2. **方法**选**视图**可切换显隐，**参考**在编辑时维持可见。设好打开时的**默认状态**，留意**可见性**是否覆盖它。

![眼睛图标 → 当前视图 · 图层属性 → 查看、打印、导出 · 拼合图层 → 仅保留可见内容](./assets/layer-states.svg)

3. 分别设置**打印**和**导出**。可见的辅助线可以不印，隐藏的图层也可能设为始终打印。用打印预览核对输出状态。

4. 在副本用**选项 > 合并图层**指定目标，只合并所选图层。**拼合图层**仅保留可见内容，舍弃隐藏内容并移除所有图层开关。两种操作都无法撤销。
