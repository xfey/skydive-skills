---
name: obs-studio-websocket-sessions
title: "WebSocket 服务器与客户端会话"
description: "连接远程控制器，区分服务器已启动与客户端已通过身份识别。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["WebSocket 服务器设置", "开启身份认证", "已连接的 WebSocket 会话"]
sources:
  - title: "Remote Control Guide"
    url: "https://obsproject.com/zh-cn/kb/remote-control-guide"
  - title: "OBS Studio · obs-websocket · zh-CN"
    url: "https://github.com/obsproject/obs-websocket/blob/master/data/locale/zh-CN.ini"
---

# WebSocket 服务器与客户端会话

OBS 内置 WebSocket 5.x 服务器。控制器连接运行 OBS 的电脑，通过身份认证后即可发送场景和输出指令。

1. 打开`工具 > WebSocket 服务器设置`，勾选`开启 WebSocket 服务器`。设置`服务器端口`，默认 **4455**，再点`应用`。

2. 保持`开启身份认证`勾选。用`生成密码`更换口令后，同步更新各控制端保存的`服务器密码`。

3. 点`显示连接信息`。本机客户端可填 127.0.0.1，其他设备填写同一网络中 OBS 主机的地址。多网卡时核对`服务器 IP（最佳猜测）`。

![通过服务器端口与密码建立已识别的 WebSocket 会话](./assets/diagram.svg)

4. 在`已连接的 WebSocket 会话`中核对`远程地址`和`已识别`。切换场景时观察`消息传入/传出`，可区分已连接但空闲的客户端和未连接的客户端。

5. `踢出`只断开一个会话。要阻止新连接需关闭服务器。安全模式会禁用 WebSocket。
