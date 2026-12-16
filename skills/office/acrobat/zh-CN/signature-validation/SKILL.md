---
name: acrobat-signature-validation
title: "可信时间戳与签名验证"
description: "分别检查签名时间、证书信任、文档完整性与签名后的更改。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["时间戳", "验证签名", "签名属性"]
sources:
  - title: "添加时间戳"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/e-sign-documents/fill-sign-documents/add-time-stamps.html"
  - title: "验证数字签名"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/e-sign-documents/manage-digital-signatures/validate-digital-sign.html"
  - title: "比较已签名文档版本"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/e-sign-documents/manage-digital-signatures/compare-versions.html"
---

# 可信时间戳与签名验证

分别检查签名时间、证书信任、文档完整性与签名后的更改。

1. 在`Acrobat > 首选项`（Windows `菜单 > 首选项`）打开**签名 > 文档时间戳 > 更多 > 时间戳服务器**。用**新建**填服务网址，或**导入**配置，再点**设置默认值**。

2. 选`所有工具 > 使用证书 > 时间戳`为文档加时间戳并保存。在**签名**面板区分服务器时间与签名者计算机时钟。无法验证的时间戳不能证明可信时间。

![签名版本 → 完整性 · 证书 → 信任链 · 时间戳 → 服务器时间](./assets/signature-validation.svg)

3. 用**验证所有签名**或**签名 > 选项 > 验证签名**。在**签名属性 > 显示签名者的证书**查看链、有效期及吊销信息。颁发者未知本身不能证明文档遭改动。

4. 选中签名，点**选项 > 比较签名版本与当前版本**，将后续改动与认证权限对照。允许的后续填表可与完整的先前签名版本共存。
