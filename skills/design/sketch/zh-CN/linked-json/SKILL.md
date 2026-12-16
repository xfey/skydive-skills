---
name: sketch-linked-json
title: "关联 JSON 与嵌套图层命名"
description: "将整条记录映射到组或实例，让关联的文字与图片同步刷新。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["关联数据", "JSON", "图层命名", "数据源"]
sources:
  - title: "Data"
    url: "https://www.sketch.com/docs/designing/data/"
  - title: "Adding and removing Sketch Data sources"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/data/"
  - title: "Aligning layers"
    url: "https://www.sketch.com/docs/designing/layer-basics/aligning-layers/"
---

# 关联 JSON 与嵌套图层命名

用 **Sketch → Settings → Data → Add Data** 添加本地 JSON。关联图片放在同一文件夹，让一条记录同时填充图片和文字。

- 顶层用对象数组，例如 `[{"Photo":"a.png","Info":{"Title":"A"}},{"Photo":"b.png","Info":{"Title":"B"}}]`。

- 在目标组或组件内把图片层命名为 **Photo**，子组命名为 **Info**，子组内文本命名为 **Title**。拼写、大小写和层级都要对应。

![嵌套字段按名称一一对应图层树](./assets/linked-json.svg)

- 选父级，在工具栏 **Data** 或按住 Control 点击的菜单中选 JSON 源。对组或多个组件需从这两个入口应用，检查器不支持。

- 空白画布上用 **Insert → Data** 创建关联字段组。用 **Arrange → Make Grid** 重复该组以显示更多条目。

- 选绑定组用 **Layer → Data → Refresh Data**（⌃⇧D）。只有某字段为空时，对照记录检查该层的完整父级路径及图片文件名。
