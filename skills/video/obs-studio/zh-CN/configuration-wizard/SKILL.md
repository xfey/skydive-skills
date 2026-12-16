---
name: obs-studio-configuration-wizard
title: "自动配置向导与配置文件测试"
description: "用不同配置文件比较经过带宽测试的直播设置和本地录制设置。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动配置向导", "配置文件", "优先选择硬件编码"]
sources:
  - title: "Quick Start Guide"
    url: "https://obsproject.com/zh-cn/kb/quick-start-guide"
  - title: "Profiles"
    url: "https://obsproject.com/zh-cn/kb/profiles"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 自动配置向导与配置文件测试

向导为当前配置文件推荐一组起始参数。用途决定测试哪些限制条件。

1. 用`配置文件 > 复制`保留原输出设置，在副本中运行`工具 > 自动配置向导`。

2. 网络推流选`优先优化直播，其次为录制`，本地编码选`仅优化录制，将不会优化直播`，只需输出摄像画面则选`只使用虚拟摄像头`。

3. 在`视频设置`中选画布大小。资源有限时`60 或 30 均可，优先选择 60`侧重运动流畅度，`60 或 30 均可，优先高分辨率`允许向导降低帧率以保留细节。

![向导中的直播、录制和摄像头三条分支](./assets/diagram.svg)

4. 推流时选择平台，连接账户或输入推流码。`通过带宽测试估计码率(可能需要几分钟)`测量到平台的实际链路，`优先选择硬件编码`倾向于使用可用的硬件编码器。

5. 在`最终结果`中核对分辨率、帧率和编码器，再点`应用设置`。切回原配置文件就能恢复此前的输出参数。
