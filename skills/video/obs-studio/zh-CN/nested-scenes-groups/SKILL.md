---
name: obs-studio-nested-scenes-groups
title: "嵌套场景与局部分组"
description: "复用带边框的摄像画面，区分子场景画布和群组内容边界。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["场景", "群组", "对所选项目进行分组"]
sources:
  - title: "Sources Guide"
    url: "https://obsproject.com/zh-cn/kb/sources-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 嵌套场景与局部分组

分组适合同一布局中联动多个项目。嵌套场景则让多套布局共用一份合成内容。

1. 在`源`中按住 **⌘**（Windows/Linux 用 **Ctrl**）多选，右击选`对所选项目进行分组`。拖动群组可移动全部子项。

2. 展开群组可单独编辑。外框随内容变化，移动边缘项目也可能改变框的尺寸。`取消分组`可将各行移回上层。

3. 需要复用构图时，在`场景`点 + 新建场景。在`源`中把边框放到摄像机上方，未使用的画布保留透明。

![摄像机和边框组成子场景，由两个父场景复用](./assets/diagram.svg)

4. 每个父场景都在`源`点 +，选择`场景`并指定现有子场景。引入的是整个子场景画布，包含透明边距。

5. 在父场景分别裁剪和定位嵌套项。只需在子场景改一次摄像机或边框即可同步更新。保持单向嵌套，避免循环引用。
