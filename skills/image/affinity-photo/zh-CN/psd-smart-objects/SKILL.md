---
name: affinity-photo-psd-smart-objects
title: "PSD 智能对象导入与导出精度"
description: "将支持的智能对象作为嵌入式文档导入，并选择导出 PSD 时保留可编辑性的属性。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["PSD", "兼容性模式", "智能对象", "保留精度", "保留可编辑性"]
sources:
  - title: "Affinity Photo 2 · 放置内容"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Media/placeImages.html"
  - title: "Affinity Photo 2 · Settings"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/preferences.html"
  - title: "Affinity Photo 2 · 导出设置"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/ExportPersona/exportSettings.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# PSD 智能对象导入与导出精度

将支持的智能对象作为嵌入式文档导入，并选择导出 PSD 时保留可编辑性的属性。

1. 打开 PSD 前，启用 **设置 > 常规 > 尽可能导入 PSD 智能对象**。支持的智能对象会转成嵌入式文档，默认则转为像素图层。链接的智能对象不参与嵌入转换。

2. 需要编辑文字时启用 **将 PSD 文本作为文本而不是位图导入**。**文件 > 放置** 把 PSD 作为文档资源。编辑嵌入的 PSD 会将内部内容转换为 Affinity 数据。

![PSD 智能对象导入与导出精度 · 智能对象 · 保留精度 · 保留可编辑性](./assets/controls.svg)

3. 按 **⌘⌥⇧S**（**Ctrl+Alt+Shift+S**）打开 **文件 > 导出** 并选择 PSD。**兼容性模式** 改善其他应用的读取能力。**栅格化所有图层** 会保留层级并渲染每层内容。

4. 渐变、调整和图层特效可选 **保留精度** 将对应属性栅格化，或选 **保留可编辑性** 传递支持的设置。保留 .afphoto 母版以继续编辑原生实时滤镜。
