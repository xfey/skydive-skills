---
name: powertoys-borders-connect
title: "用无边框鼠标配对多台计算机"
description: "连接最多四台计算机，并在更换密钥前判断连接状态。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["无边框鼠标", "安全密钥", "设备布局"]
sources:
  - title: "无边框鼠标 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-without-borders"
---

# 用无边框鼠标配对多台计算机

连接最多四台计算机，并在更换密钥前判断连接状态。

1. 在同一网络各台电脑上启用 **PowerToys 设置 > 无边框鼠标（Mouse Without Borders）**。记下第一台的本地主机名。

2. 在第一台选择**新建密钥**。再次生成会重置当前连接，添加其他电脑时沿用同一密钥。

3. 在第二台输入第一台的主机名和**安全密钥**，选**连接**。其余电脑重复该操作。

![第一台 — 主机名与密钥 → 第二台 — 连接 → 绿色 — 已连接](./assets/diagram.svg)

4. 查看**设备布局**。蓝色表示握手，绿色表示已连接，褐色表示密钥无效。更正配对信息后使用**刷新连接**。

5. **仅限同一子网**会限制可连接的电脑。要控制管理员窗口或锁屏界面，需在受控端以管理员身份启动 PowerToys 并开启**使用服务**。
