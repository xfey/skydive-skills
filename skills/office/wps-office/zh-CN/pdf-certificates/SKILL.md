---
name: wps-office-pdf-certificates
title: "证书签名、时间戳与验证"
description: "放置签名域、选择签名证书并判断验证结果。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS PDF", "签名域", "证书签名", "验证签名"]
sources:
  - title: "WPS PDF签名域功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2081942050975731714"
  - title: "WPS PDF验证签名功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2080534319499333634"
  - title: "WPS PDF时间戳功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2081942542124535810"
  - title: "PDF证书签名与普通签名盖章有什么不同？-WPS学堂"
    url: "https://www.wps.cn/learning/question/detail/id/332358.html"
  - title: "Guide to Using Certificate Signature Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2080534318727581697-guide-to-using-certificate-signature-feature-in-wps-pdf"
---

# 证书签名、时间戳与验证

Windows WPS PDF 用 `保护 > 签名域` 放置待签位置，右键 **编辑** 可调大小。Mac 版需提供证书工具才能完成此流程。

1. 空签名域只预留位置。点该域或用 **证书签名**，选已有签名证书，按提示完成签署。

2. **保护 > 时间戳** 打开时间戳服务器管理。添加或选用签署流程指定的服务。时间证明与签名证书的可信状态需分别判断。

![签名域 · 证书签名 · 验证签名](./assets/pdf-certificates.svg)

3. 保存签署版后用 **保护 > 验证签名**，分别检查内容变更与证书信任。自签名证书在其他阅读端可能未被信任。

4. 签署后再改正文可能导致签名失效。页序调整与压缩应在签署前完成，并保留验证通过的版本。
