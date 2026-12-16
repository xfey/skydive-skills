---
name: after-effects-proxy-render-switch
title: "创建代理与渲染时的源文件选择"
description: "渲染并关联低分辨率代理，按渲染队列项选择原始素材或代理。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["创建代理", "渲染队列", "渲染后动作", "全分辨率"]
sources:
  - title: "在 After Effects 中使用素材项目"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-footage-items/manage-footage-items/footage-items.html"
  - title: "在 After Effects CC 中进行渲染和导出的基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
---

# 创建代理与渲染时的源文件选择

代理会在所有引用该项目项的合成里生效。保持时长、帧速率和宽高比一致。

1. 在 **项目** 选高负载片段或预合成，选 `文件 > 创建代理 > 影片`。新队列项已设好 **渲染后动作 > 设置代理**。

2. 打开 **渲染设置**，将 **分辨率** 调到 **四分之一**，3840 × 2160 的素材会变为 960 × 540。保留全时长和原帧速率。

![项目开关、原素材、四分之一尺寸、最终渲染](./assets/diagram.svg)

3. 在 **输出模块** 选 **QuickTime**。不透明素材可用 **Apple ProRes 422 Proxy**，透明图形换用支持 Alpha 的编码并选 **RGB + Alpha**。

4. 指定 **输出到** 并点 **渲染**。项目项旁的实心框表示正在使用代理，点方框可与原素材对比。

5. 交付时打开主合成的 **渲染设置**，将 **代理使用** 设为 **不使用代理**，**分辨率** 设为 **完整**。代理仍保持关联，便于继续修改。
