---
name: sketch-library-updates
title: "按需更新与替换库组件"
description: "逐项审阅变更，暂缓部分更新，并在库之间替换同名同路径资源。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["组件更新", "替换库", "切换组件", "星标版本"]
sources:
  - title: "Updating Library components"
    url: "https://www.sketch.com/docs/libraries/updating-library-components/"
  - title: "Renaming and replacing Libraries"
    url: "https://www.sketch.com/docs/libraries/renaming-and-replacing-libraries/"
  - title: "Replacing components"
    url: "https://www.sketch.com/docs/components-and-styles/replacing/"
---

# 按需更新与替换库组件

点工具栏 **Library Update Available** 进入设置获取库版本。**Component Updates Available** 打开当前文档的变更审阅。

- 逐项选择并对比预览。取消勾选要暂缓的组件、样式、变量或模板，再点 **Update Components**。

- 要手动审阅，关闭 **Settings → Libraries → Automatically download and update Libraries**。库启用星标版本后，后续草稿需加星才会推送。

![一项更新、一项暂缓，另一项路径不匹配](./assets/library-updates.svg)

- 切换来源前先安装目标库。**Edit → Replace Library** 同时匹配名称和组路径。两库中的 **Controls/Small** 等路径需一致。

- 选择 **All Components** 或单一资源类型，再选 **Replacement Library**。只替换画布选区用 **Edit → Replace Selected Components**。

- 单个组件无法同名匹配时按 **⌥⌘R** 搜名称，按需启用 **Preserve dimensions when replacing** 后按 **Return**。
