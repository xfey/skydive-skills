---
name: premiere-pro-mogrt-media-replacement
title: "替换 MOGRT 占位素材并区分独立标题与源图形"
description: "安装模板，替换公开的媒体占位，并控制标题改字是否同步到其他实例。"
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

# 替换 MOGRT 占位素材并区分独立标题与源图形

不同嘉宾各用独立模板实例。反复出现的栏目名可用 Premiere 源图形统一管理。

1. 在**窗口 > 图形模板 > 我的模板**点**安装动态图形模板**，选 .mogrt，再把缩略图拖到 V2。这里承接旧版**基本图形**的浏览功能。
2. 选时间轴实例，打开**窗口 > 属性**，修改模板公开的文本和颜色。另一位嘉宾从模板面板重新拖入一个实例。

![只替换公开的图片占位](./assets/before-after.png)

3. 模板支持**媒体替换**时，将**项目**里的标志拖到**属性**中的占位缩略图。调整占位内素材的缩放和位置，让边框保持不动。
4. 若没有媒体缩略图，说明作者未开放替换槽。移动整个图形会连文字和边框一起移位，此版式需要带可替换图片的模板。
5. 若栏目名是用 **T** 在 Premiere 内创建的，选它并执行**图形和字幕 > 升级到源图形**。重复使用新生成的项目项，改字会同步到全部实例。

![哪些文字会同步修改？](./assets/instances.svg)
