---
name: photoshop-remove-distractions
title: "移除工具的处理模式与查找干扰物"
description: "选择移除工具的填补方式，修正自动检测范围，用蒙版独立控制各次修补。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [移除工具, 查找干扰物, 电线, 路人]
sources:
  - title: "在 Photoshop 中移除电线、人物和干扰物 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/remove-objects-fill-space/remove-wires-people-distractions.html"
  - title: "在 Photoshop 中移除图像中的对象 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/remove-objects-fill-space/remove-unwanted-objects-and-distractions.html"
  - title: "AI Remove Distractions in Photoshop, auto remove people and power lines - PhotoshopCAFE"
    url: "https://photoshopcafe.com/ai-remove-distractions-in-photoshop-auto-remove-people-and-power-lines/"
---

# 移除工具的处理模式与查找干扰物

选项栏的 **模式** 设为 **自动** 时可能使用生成式 AI。选 **生成式 AI 已开启** 强制使用，选 **生成式 AI 已关闭** 禁用。

1. 从 **J** 工具组选 **移除工具**。按 **Shift+Cmd+N**（Windows **Shift+Ctrl+N**）新建空白层，勾选 **对所有图层取样**，读取可见图层，只在活动层写入修补结果。
2. 在选项栏选 **查找干扰物 > 电线和电缆**，检测后会直接移除。给修补层加白蒙版，在误删的线条处刷黑恢复。

![分次移除，电线与路人，移除电线，保留主体](./assets/diagram.svg)

3. 另建一层，选 **查找干扰物 > 人物** 或新版中的 **一般干扰物**。对照高亮区域，用 **+** 补选遗漏处，用 **−** 排除要保留的细节。
4. 点对勾提交。若有残片，关闭 **每次描边后移除**，刷完同一物体的所有残片后一起提交，避免互相取样。

![修补图层，人物，电线和电缆，原图](./assets/settings.svg)
