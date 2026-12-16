---
name: davinci-resolve-adjustment-compound-clips
title: "调整片段的覆盖范围与复合片段的嵌套"
description: "在下方多条轨道上统一应用效果，或把指定片段封装为可以进入编辑的嵌套时间线。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["调整片段", "复合片段", "原位分解"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 907–911, 1013"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=907"
---

# 调整片段的覆盖范围与复合片段的嵌套

调整片段处理其时长内的下层合成结果。复合片段只包含创建时选中的时间线项目。

1. 按 **Shift+4** 到剪辑页，从 `特效 > 工具箱 > 特效 > 调整片段` 拖到目标轨道上方。修剪两端限定区间，再添加 Resolve FX 或调色。

2. 把标题移到调整片段上方即可排除标题。移动调整片段会改变处理对象。拖回媒体池可复用设置。

3. 若只处理指定项目，跨轨选中后右键 → `新建复合片段`，命名并点击 `创建`。可对生成的片段做整体变换。

![调整片段跨越切点，复合片段包住内部片段](./assets/diagram.svg)

4. 右键点击复合片段 → `在时间线中打开` 可编辑内部。内部修改同步到该复合片段的其他用例，外层检查器的变换则属于各自实例。

5. 用 `原位分解复合片段` 将当前实例展开回各轨道。若外层调色依赖合成结果，应保留容器。
