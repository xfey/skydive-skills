---
name: obs-studio-profiles-scene-collections
title: "配置文件与场景集合"
description: "独立切换输出参数和场景布局，分别迁移两类设置。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["配置文件", "场景集合", "全局音频设备"]
sources:
  - title: "Profiles"
    url: "https://obsproject.com/zh-cn/kb/profiles"
  - title: "Scene Collections"
    url: "https://obsproject.com/zh-cn/kb/scene-collections"
---

# 配置文件与场景集合

每次运行同时使用一个配置文件和一个场景集合。更换直播平台时可以沿用全部源的位置。

1. 在`配置文件`中用`新建…`从默认值开始，或用`复制`保留当前参数。切到新配置后，在`设置`中调整`直播`、`输出`和`视频`。

2. 用`场景集合 > 复制`独立复制场景、源、滤镜和转场。`设置 > 音频 > 全局音频设备`也随集合保存。

3. 配置文件之间保持画布尺寸一致，源坐标就能沿用。只想缩小成片时，单独修改缩放后的输出分辨率。

![两套配置文件可分别搭配任一场景集合](./assets/diagram.svg)

4. 分别在两个菜单点`导出…`。在目标电脑上各用一次`导入…`，分别选择配置文件夹和场景集合 JSON。

5. 媒体文件需另行搬移。导入集合后用`文件 > 检查缺少的文件`重新指定路径。
