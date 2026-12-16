---
name: reaper-markers-regions
title: "标记、区域与内容联动"
description: "为时间点和区间命名，移动区域时选择是否带上编排内容。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["标记", "区域", "区域管理器"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 179"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=179"
  - title: "REAPER Videos · 12. Markers & Regions"
    url: "https://www.reaper.fm/videos.php#rPUFHabfdI0"
---

# 标记、区域与内容联动

1. 在光标处按 **M** 插入编号标记，或按 **⇧M**（**Shift+M**）插入并立即命名。标记代表单个位置。

2. 划出时间选区，按 **⇧R**（**Shift+R**）执行 `Markers: Insert region from time selection`。区域有两个边界，在标尺上方显示为长条。

3. **⇧ 双击**（**Shift 双击**）区域条编辑名称与颜色。拖任一边缘改变范围，下方对象的排列保持不变。

![连同内容复制区域](./assets/diagram.svg)

4. 拖动区域主体可连同媒体移动整段。**⌘ 拖动**（**Ctrl 拖动**）复制整段，也会保留中间空隙。

5. **⌥ 拖动**（**Alt 拖动**）只移动区域定义。**⌥⌘ 拖动**（**Ctrl+Alt 拖动**）将区域定义复制到其他已有素材上。

6. 打开 `View > Region/Marker Manager` 筛选名称、编辑位置。`File > Render…` 中的 `$region` 通配符会读取区域名。
