---
name: fl-studio-plugin-scan
title: "插件管理器扫描与收藏"
description: "查找 VST3、AU 与 CLAP 插件，验证乐器类型并加入插件选取器。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["插件管理器", "验证插件", "VST3", "AU", "CLAP"]
sources:
  - title: "Image-Line · Installing Plugins"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_externalplugins.htm"
  - title: "Image-Line · Plugin Standards"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins_supported.htm"
---

# 插件管理器扫描与收藏

1. 打开【选项 > 管理插件】。在插件管理器查看插件搜索路径。VST3、macOS 的 AU 和 CLAP 使用系统目录。自定义 VST2 目录用带加号的文件夹按钮添加。

2. 跨平台交换工程时选择两端均可用的格式。AU 在 macOS 上运行。FL Studio 从 2024.1 起支持 CLAP。

3. 勾选验证插件并点击【查找已安装插件】。验证会加载插件，区分音源与效果。更新插件后可启用重新扫描已验证插件。

![扫描 → 已安装插件 · 验证 → 音源与效果 · 收藏 → 插件选取器 · F8](./assets/diagram.svg)

4. 在【浏览器 > 插件数据库 > 已安装】下查看【音源】或【效果】的新增分组。乐器拖到 **F6**，效果拖到 **F9** 的槽位。

5. 在插件管理器标为收藏后，可从添加菜单或 **F8** 选取器访问。要保存缩略图与初始设置，打开目标数据库分类，选【插件封装器菜单 > 添加到插件数据库（标为收藏）】。
