---
name: affinity-designer-svg-export
title: "SVG 坐标、变换、视图框与 ID"
description: "控制 SVG 几何、文字兼容性和后续使用的标记结构。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["设置视图框", "平面化变换", "相对坐标", "SVG", "ID"]
sources:
  - title: "Affinity Designer 2 · 导出"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ShareSavePrint/export.html"
  - title: "Affinity Designer 2 · 导出设置"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportSettings.html"
  - title: "Affinity Designer 2 · 使用 SVG"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ShareSavePrint/createSVG.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# SVG 坐标、变换、视图框与 ID

控制 SVG 几何、文字兼容性和后续使用的标记结构。

1. 按 **⌥⇧⌘S**（**Ctrl+Alt+Shift+S**）打开**文件 > 导出**，选择 **SVG**。**区域**中的**仅限选取项**排除其他对象，**选择区域**包含交叠图稿。开启**高级 > 设置视图框**写入输出区域的原点与尺寸。

2. 开启**平面化变换**将变换固定到几何中以改善兼容性。关闭可保留可编辑变换。**相对坐标**保存对象的相对位置，**更长的文本跨度**单独控制文字定位。

![SVG 坐标、变换、视图框与 ID · 设置视图框 · 平面化变换 · 相对坐标](./assets/controls.svg)

3. **将文本导出为曲线**可解除字体依赖。纯矢量交付前先简化不支持的特效。**栅格化 > 无任何内容**会省略不支持的元素，**不支持的属性**可能嵌入栅格内容。

4. 给图层设置唯一名称，开启**添加断行**便于检查 SVG。绑定选择器前查看输出文件的 `id`、`url(#…)` 引用和 `viewBox`。导出时可能生成或改写标识符。
