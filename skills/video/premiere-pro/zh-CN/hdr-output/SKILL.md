---
name: premiere-pro-hdr-output
title: "HDR 输出：Rec.2100 HLG、PQ 与 HEVC 元数据"
description: "按指定 HDR 传递函数统一序列输出、监看及 10 位 HEVC 编码。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["HDR", "Rec.2100", "HLG", "PQ", "HEVC"]
sources:
  - title: "在 Premiere 中配置序列输出色彩空间"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/set-up-color-management/configure-sequence-output-color-space.html"
  - title: "在 Mac 上为 YouTube 创建并导出 HDR 视频"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/create-and-export-hdr-videos-for-youtube-on-mac.html"
  - title: "Premiere 视频编码设置参考"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/video-encoding-settings.html"
---

# HDR 输出：Rec.2100 HLG、PQ 与 HEVC 元数据

HLG 表达相对信号，PQ 表达绝对显示亮度。只改标签无法完成两者间的转换。

1. 打开**序列 > 序列设置**，展开色彩管理控件，在**输出色彩空间**按交付规范选择 **Rec.2100 HLG** 或 **Rec.2100 PQ**。

2. 调色前核对源色彩空间。使用 HDR 显示器，启用**显示色彩管理**及设备支持的**扩展动态范围监测**。在 HDR 示波器查看峰值。

3. 按 **Cmd+M**（Windows **Ctrl+M**）。PQ 输出在**预设**菜单选**更多预设**，搜索 **HEVC - 匹配源 - PQ**。HLG 则选择对应的 HLG 输出。

![HDR 传递函数与母版元数据](./assets/controls.svg)

4. 在**视频**中核对**配置文件 > Main 10**、导出色彩空间和尺寸。10 位精度本身不指定传递函数。

5. 写入 HDR10 PQ 元数据时采用母版显示器实际原色与亮度。**MaxCLL** 表示内容最大亮度，**MaxFALL** 表示最高帧平均亮度。
