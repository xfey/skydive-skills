---
name: davinci-resolve-smart-bin-keywords
title: "智能媒体夹规则与关键词元数据"
description: "批量添加关键词，嵌套全部与任一条件，建立动态筛选。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["媒体池", "关键词", "智能媒体夹", "元数据"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 389–393, 409–412"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=389"
---

# 智能媒体夹规则与关键词元数据

智能媒体夹只显示符合条件的媒体池项目，原位置保持不变。同一片段可随元数据变化同时出现在多个结果中。

1. 按 **Shift+2** 到媒体页，多选片段，打开 `元数据`，在 `关键词` 输入文字，用方向键选择建议项并按 **Return**（Windows **Enter**）。批量修改后点击 `保存`。

2. 选择 `媒体池 > … > 显示智能媒体夹`，在智能媒体夹区域空白处右键 → `创建智能媒体夹`。

3. 选择含关键词的元数据类别，将运算符设为包含，输入标签。点 **+** 追加条件。

![全部、任一与嵌套关键词条件的逻辑关系](./assets/diagram.svg)

4. 选 `全部` 时所有条件须同时成立。选 `任一` 时满足一个即可。按住 **Option**（Windows **Alt**）点击 **+**，可在全部条件下嵌套任一组，例如包含某关键词且来自两个指定机位之一。

5. 把片段拖到自动建立的关键词、镜头或场景媒体夹会写入对应元数据。自定义规则媒体夹不能通过拖入强制收录。
