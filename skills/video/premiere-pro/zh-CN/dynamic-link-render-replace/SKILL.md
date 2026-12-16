---
name: premiere-pro-dynamic-link-render-replace
title: "Adobe 动态链接：链接合成、渲染并替换与还原"
description: "在实时 After Effects 合成与可保留 Alpha 的渲染文件之间切换。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["动态链接", "After Effects", "渲染并替换", "透明通道"]
sources:
  - title: "在 Premiere 中将片段替换为 After Effects 合成 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/replace-clips-with-a-dynamically-linked-after-effects-composition.html"
  - title: "在 After Effects 和 Premiere 之间共享素材 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/share-assets-between-after-effects-and-premiere-using-dynamic-link.html"
  - title: "在 Premiere 中渲染并替换媒体 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/render-and-replace-media-in-a-sequence.html"
  - title: "在 Premiere Pro 中还原未渲染的片段 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/replace-rendered-clips-with-original-media.html"
  - title: "How to Mask and Rotoscope Like a Pro: A Premiere Pro and After Effects Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2024/8/30/easy-roundtrip-workflow-rotoscope-masking-from-premiere-pro-to-after-effects"
---

# Adobe 动态链接：链接合成、渲染并替换与还原

链接合成读取已保存的 After Effects 项目。渲染替换后，时间轴在还原前使用媒体文件。

1. Premiere 与 After Effects 使用相同主版本。选中时间轴剪辑，右键选**用 After Effects 合成替换**，以选区创建合成。

2. 按 **Cmd+S**（Windows **Ctrl+S**）保存 .aep，Premiere 中的合成随之更新。已有合成用**文件 > Adobe 动态链接 > 导入 After Effects 合成**。

![用链接合成替换镜头](./assets/link.svg)

3. 回到 Premiere 选链接合成，选**剪辑 > 渲染并替换**，指定单独目录。透明图形选**具有 Alpha 的 GoPro CineForm**，让下层继续透出。

4. 不透明画面可选匹配的中间编码预设。只在需要把效果固化时勾**包含视频效果**，渲染后这些控件将不可调。

5. 返修时选**剪辑 > 还原未渲染**，修改并保存原 AE 合成，再次渲染。项目旁保留 .aep 和合成依赖的素材。

![回放与返修切换](./assets/restore.svg)
