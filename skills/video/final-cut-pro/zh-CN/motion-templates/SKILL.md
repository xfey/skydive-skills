---
name: final-cut-pro-motion-templates
title: "Motion 标题字幕模板与发布控制"
description: "开放可复用的标题字幕控制，保护片头与片尾动画。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["Motion 模板", "发布", "构件出现"]
sources:
  - title: "Apple · 在 Motion 中修改字幕"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver1934c6b94/mac"
  - title: "Apple · 管理 Motion 内容"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver37e11fb98/mac"
  - title: "Apple · 将控制发布到 Final Cut Pro"
    url: "https://support.apple.com/zh-cn/guide/motion/motna47583a5/mac"
  - title: "Apple · 添加模板标记"
    url: "https://support.apple.com/zh-cn/guide/motion/motn141bc9de/mac"
---

# Motion 标题字幕模板与发布控制

发布的参数可在 Final Cut Pro 中编辑。模板标记决定修改时长时动画如何伸缩。

1. 按 **⌥⌘1** 打开“标题字幕和发生器”。按住 **⌃** 点按字幕，选“在 Motion 中打开副本”。Mac 上需安装 Motion。

2. 在 Motion 中打开参数旁的动画菜单，选“发布”。选择项目对象，给发布的控制重新命名并排序。

![两种长度下的模板时序，构件出现、伸缩区、构件消失](./assets/diagram.svg)

3. 在入场结束处和出场开始处设置项目标记，指定“构件出现”和“构件消失”类型，让中段吸收时间长度变化。

4. 在 Motion 中选“文件 > 保存为”，设定名称和类别并点按“发布”。在 Final Cut Pro 应用新字幕，打开标题字幕检查器。

5. 迁移时按 **⌃⌘J** 将“Motion 内容”设为“在资源库中”，再选“文件 > 整合 Motion 内容”。第三方插件仍需另装。
