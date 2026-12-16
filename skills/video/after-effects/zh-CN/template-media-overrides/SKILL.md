---
name: after-effects-template-media-overrides
title: "基本属性：实例覆盖与媒体替换"
description: "发布媒体和文本控件，在嵌套图层改写实例值，用拉取和推送管理源链接。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["基本属性", "媒体替换", "预合成", "实例覆盖"]
sources:
  - title: "创建具有可替换媒体的动态图形模板。"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/motion-graphics/work-with-motion-graphics-templates/replace-media-motion-graphics-templates.html"
  - title: "使用基本属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/motion-graphics/essential-properties/essential-properties.html"
---

# 基本属性：实例覆盖与媒体替换

嵌套图层默认继承已开放的属性值，实例可单独改写这些值。源合成内部的动画仍由各实例共用。

1. 在 `窗口 > 基本图形` 将 **主要** 设为源合成。在该合成的时间轴选中要开放的媒体图层或属性。

2. 把素材 **图层** 拖入面板，生成媒体替换缩略图。另行拖入 **源文本** 等单个 **属性** 可开放对应数值。

![同一个源合成、源、实例 A、实例 B](./assets/diagram.svg)

3. 将源合成嵌入另一合成，按 **Cmd+D**（Windows **Ctrl+D**）复制图层。展开待修改实例的 **基本属性**。

4. 从 **项目** 面板将兼容素材拖到缩略图，出现蓝框后松手。文本属性可按住 **Control** 单击（Windows **右击**），选 **编辑值**。

5. **拉取** 放弃本地改写，恢复源值。**推送** 将改写内容写回源属性并更新其他已链接实例。两种操作都会恢复该属性的链接。
