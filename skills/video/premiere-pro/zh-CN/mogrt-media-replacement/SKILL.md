---
name: premiere-pro-mogrt-media-replacement
title: "图形模板：MOGRT 媒体替换与源图形"
description: "编辑模板公开控件，适配替换媒体，区分独立实例与共享源图形。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["MOGRT", "图形模板", "媒体替换", "源图形", "基本图形"]
sources:
  - title: "在 Premiere 中安装动态图形模板 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/use-motion-graphics-templates/install-motion-graphics-templates.html"
  - title: "在 Premiere 中自定义动态图形模板 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/use-motion-graphics-templates/customize-motion-graphics-templates.html"
  - title: "动态图形模板中的媒体替换 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/use-motion-graphics-templates/media-replacement-in-motion-graphics-templates.html"
  - title: "在 Premiere 中创建源图形 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/create-source-graphics.html"
---

# 图形模板：MOGRT 媒体替换与源图形

**图形模板**用于浏览模板，**属性**编辑当前时间轴实例。Premiere 源图形能在多个实例间共享内容。

1. 在**窗口 > 图形模板 > 我的模板**点**安装动态图形模板**，选 .mogrt，再把缩略图拖到 V2。这里承接旧版**基本图形**的浏览功能。

2. 选中图形，打开**窗口 > 属性**。可编辑的文本、颜色和媒体由模板作者决定。重新拖入模板可建立独立实例。

![只替换公开的图片占位](./assets/before-after.png)

3. 模板支持**媒体替换**时，把**项目**中的素材拖至**属性**的占位缩略图。在占位内调整缩放和位置，只改变替换内容。

4. 完整适配可能留边，填满占位可能裁切边缘。没有公开媒体缩略图时，只能调整作者提供的其他控件。

5. 选中 Premiere 内创建的图形，执行**图形和字幕 > 升级到源图形**，复用生成的项目项。修改源文字会更新所有关联实例。

![哪些文字会同步修改？](./assets/instances.svg)
