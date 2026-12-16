---
name: acrobat-preflight-fixups
title: "字体、页面缩放与批注的单个修正"
description: "限定单项修正范围，分清嵌入字体、转轮廓、缩放与拼合的后果。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["印前检查", "单个修正", "嵌入字体", "缩放页面"]
sources:
  - title: "使用“印前检查”工具更正问题区域 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/correcting-problem-areas-preflight-tool.html"
  - title: "印前检查库 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/preflight-libraries-acrobat-pro.html"
  - title: "查看印前检查结果、对象和资源 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/viewing-preflight-results-objects-resources.html"
---

# 字体、页面缩放与批注的单个修正

限定单项修正范围，分清嵌入字体、转轮廓、缩放与拼合的后果。

1. 选`所有工具 > 使用印刷生产 > 印前检查`，点扳手**选择单个修正**。跨库搜索操作。需要修改目标尺寸或条件时用**选项 > 复制修正**保留原有设置。

2. 搜`嵌入字体`可保留活动文字。缺少字体文件或授权受限时可能无法嵌入。将字体转换为轮廓的修正把字形变成路径，会损失普通文本搜索、标签语义和文字编辑能力。

![嵌入字体 → 保留文本 · 转轮廓 → 字形变路径 · 拼合 → 标记并入页面](./assets/preflight-fixups.svg)

3. 搜`缩放页面`，查看目标尺寸、长宽比处理和页面框。内容缩放会改变测量距离，裁切仅改可见边界。调整尺寸后核对修剪框和出血框。

4. 搜`拼合批注`，确认是否也处理表单域。在副本执行**修正**并查看**结果**。修正永久改变匹配对象，单个检查仅报告匹配项。
