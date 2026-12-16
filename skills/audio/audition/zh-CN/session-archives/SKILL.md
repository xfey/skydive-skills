---
name: audition-session-archives
title: "会话模板与可移植的 SESX 存档"
description: "复用混合器布局，将会话与源媒体打包以迁移或继续编辑。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["将会话导出为模板", "全部保存", "保存关联文件的副本"]
sources:
  - title: "在 Audition 中保存和导出音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "在 Audition 中创建、打开或导入音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/creating-opening-files.html"
  - title: "将视频应用程序与 Adobe Audition 结合使用 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/video-and-surround-sound/video-applications.html"
---

# 会话模板与可移植的 SESX 存档

模板可以含剪辑，保存的 SESX 只记录引用。可移植副本还要带上引用的音频。

1. 布置音轨、总线和效果组预设，移除不需要复用的剪辑。选`文件 > 导出 > 将会话导出为模板`。

2. 选`文件 > 新建 > 多轨会话`，在**模板**中选已保存的模板。模板内的现有剪辑仍依赖原媒体。

![模板 · 轨道与效果 · 全部保存 · SESX 与音频文件 · 会话存档 · 复制关联文件](./assets/diagram.svg)

3. 用 **⌘S**（Ctrl+S）保存当前会话，或用`文件 > 全部保存`将会话及更改的音频文件保存到各自当前位置。

4. 要生成可移植副本，选`文件 > 导出 > 会话`，勾选**保存关联文件的副本**。在**选项**中可统一转换源文件格式或采样类型。

5. 在**媒体选项**保留完整源文件方便后续滑动编辑，或只留使用区间。源素材足够时，**句柄持续时间**可在每端增加最多十秒。
