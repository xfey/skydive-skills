---
name: obs-studio-safe-mode-logs
title: "安全模式与会话日志"
description: "隔离第三方扩展，对照故障会话和安全模式下的启动日志。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["安全模式", "日志文件", "查看当前日志"]
sources:
  - title: "Launch Parameters"
    url: "https://obsproject.com/zh-cn/kb/launch-parameters"
  - title: "Plugins Guide"
    url: "https://obsproject.com/zh-cn/kb/plugins-guide"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 安全模式与会话日志

安全模式会改变启动时加载的组件。新建配置文件只改变输出等设置，扩展仍照常加载。

1. 异常退出后选`以安全模式运行`。已打开 OBS 时，可在提供该命令的版本中点`帮助 > 以安全模式重启`。标题栏会标出`安全模式`。

2. 此时第三方插件、脚本和 WebSocket 都被禁用。依赖插件的源可能缺失，远程控制也会中断。

3. 用`帮助 > 日志文件 > 查看当前日志`打开本次启动日志，用`显示日志文件`按时间找到上次运行的文件。

![安全模式保留内置源，禁用三类扩展](./assets/diagram.svg)

4. 对比模块加载记录及同一操作附近的首条错误。仅凭启动成功还无法区分是脚本故障还是插件故障。

5. 点`帮助 > 以正常模式重启`。逐项恢复或更新可疑组件，在相同配置文件和场景集合下重复触发故障的操作。
