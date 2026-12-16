---
name: cloudflare-rocket-loader
title: "Rocket Loader 执行时机与脚本排除"
description: "推迟 JavaScript 执行，识别依赖原始时序的脚本。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Rocket Loader", "Auto Minify", "JavaScript"]
sources:
  - title: "Cloudflare Docs · Enable"
    url: "https://developers.cloudflare.com/speed/optimization/content/rocket-loader/enable/"
  - title: "Cloudflare Docs · Turn off Auto Minify via API"
    url: "https://developers.cloudflare.com/speed/optimization/content/troubleshooting/disable-auto-minify/"
---

# Rocket Loader 执行时机与脚本排除

**域 → 速度 → 设置 → 内容优化 → Rocket Loader**

推迟 JavaScript 执行，识别依赖原始时序的脚本。

- Rocket Loader 将内联及外部 JavaScript 推迟到渲染后执行，同时尽量保持脚本顺序。分开比较首屏绘制与交互就绪时间。

- 开关前后对比控制台错误与网络瀑布图，检查表单、早期事件处理和依赖全局变量的脚本。

- 单个外部依赖可在原始脚本标签的 `src` 前加入 `data-cfasync="false"`。同时排除前置依赖。运行时再设置该属性已太迟。

![普通脚本 → 页面渲染 → 延后执行 / data-cfasync=false → 排除的脚本 → 原始时序](./assets/diagram.svg)

- 整个路径可到“规则 → 概述 → 创建规则 → 配置规则”，匹配文档路径，并在该范围关闭 Rocket Loader。

- Auto Minify 已弃用。HTML、CSS 和 JS 可在构建阶段精简。延迟脚本控制执行时机，与文件大小无关。
