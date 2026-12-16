---
name: fl-studio-event-editor
title: "样式事件与转换自动控制剪辑"
description: "在样式内绘制控制器事件，简化为播放列表中的独立包络。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["编辑事件", "事件编辑器", "转换为自动控制剪辑"]
sources:
  - title: "Image-Line · Event Editor"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_eventeditor.htm"
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# 样式事件与转换自动控制剪辑

1. 选择目标样式，右键点击控件 >【编辑事件】。VST/AU 控件先调参数，再选【工具 > 上次调节 > 编辑事件】。

2. 绘制工具（**P**）左键自由画线，右键拖动绘制直线。刷入工具（**B**）忽略吸附，适合密集编辑。

3. 用插值工具（**I**）在数据间连接直线。用擦除工具拖过多余事件，松开鼠标删除标记范围。

![样式事件 → 随样式重复 · 插值 → 直线段 · 转换 → 可编辑曲线](./assets/diagram.svg)

4. 每次重复该样式时事件也随之重复。需要跨样式控制时，打开【事件编辑器菜单 > 编辑 > 转换为自动控制剪辑】。

5. 调整灵敏度，在减少节点数量与保留快速变化之间取舍。在播放列表（**F5**）中可独立于样式剪辑移动或延伸结果包络。
