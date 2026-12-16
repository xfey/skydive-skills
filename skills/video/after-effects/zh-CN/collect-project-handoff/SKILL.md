---
name: after-effects-collect-project-handoff
title: "收集文件：合成依赖、代理与工程精简"
description: "指定工程副本要包含的嵌套素材、表达式数据源和代理文件。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["收集文件", "依赖项", "代理", "工程打包"]
sources:
  - title: "在 After Effects CC 中进行渲染和导出的基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
  - title: "使用数据驱动的动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/data-driven-animation/data-driven-animations.html"
---

# 收集文件：合成依赖、代理与工程精简

收集文件会生成工程副本。收集后在原工程做的修改不会自动同步到副本。

1. 保存工作工程。仅由表达式读取的 JSON 或 CSV 也拖入相关合成作为图层。若表达式单独引用其他合成，收集时一并选中。

2. 在 **项目** 面板选交付合成，选 `文件 > 依赖项 > 收集文件`。把 **收集源文件** 设为 **对于选定合成**。

![收集依赖项、选定合成、嵌套素材、交付文件夹](./assets/diagram.svg)

3. 取消 **服从代理设置**，同时带走原文件和代理。若勾选，可能只收集当前实际使用的版本。

4. 启用 **减少项目**，从副本删去未用项。可先勾选 **仅生成报告** 查看依赖清单，再取消勾选并点 **收集**，指定新文件夹。

5. 打开收集后的 AEP，查看素材路径，核对报告中的字体和效果。接收端仍需具备相应字体与第三方插件。
