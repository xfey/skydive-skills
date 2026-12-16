---
name: pixelmator-pro-profiles-proofing
title: "指定、匹配颜色描述文件与软打样"
description: "预览打印机色彩，转换到 sRGB 时尽量保持外观，区分 RGB 编辑与 CMYK 输出。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["颜色描述文件", "软打样", "显示器 P3", "CMYK"]
sources:
  - title: "关于 Mac 版 Pixelmator Pro 中的颜色管理"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix91010c515/mac"
  - title: "在 Mac 版 Pixelmator Pro 中更改图像的颜色描述文件"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixb20fc44a5/mac"
  - title: "在 Mac 版 Pixelmator Pro 中导出照片、视频和文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa7f02d291/mac"
---

# 指定、匹配颜色描述文件与软打样

1. 打开“图像 > 颜色描述文件”（⇧⌘K）。在“高级”中选已安装的 RGB 描述文件，如显示器 P3 或 sRGB。未显示方法时点按“显示详细信息”。

2. 指定描述文件会按新色彩空间解释原 RGB 数值。已知源空间而标签缺失或错误时使用。重新指定原描述文件可恢复原来的解释。

3. 匹配到描述文件会改写数值，尽量保留外观。超出 sRGB 的 P3 颜色转换后可能失去差异，再指定 P3 也无法还原。

![保留数值 / 匹配外观 / 印刷模拟](./assets/diagram.svg)

4. 用“显示 > 软打样颜色 > 启用软打样颜色”（⌘Y），再从同一子菜单选择输出描述文件。此操作仅改变预览。

5. 打印时将打印机与纸张对应的 ICC 描述文件放入系统根目录下的 `/Library/ColorSync/Profiles`。切换软打样查看超出色域的区域，再调整副本。

6. Pixelmator Pro 在 RGB 中编辑。通过“文件 > 导出”选用可指定目标 CMYK 或灰度描述文件的格式进行转换。仅软打样时文件仍为 RGB。
