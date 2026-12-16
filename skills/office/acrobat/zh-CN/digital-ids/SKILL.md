---
name: acrobat-digital-ids
title: "创建或注册签名用数字身份证"
description: "区分含私钥的 PKCS#12 身份文件与公开证书，配置签名身份。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["数字身份证", "PKCS#12", "PFX", "签名"]
sources:
  - title: "创建自签名数字身份证"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/manage-digital-ids/create-self-signed-id.html"
  - title: "注册数字 ID"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/manage-digital-ids/register-ids.html"
  - title: "添加数字签名"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/e-sign-documents/fill-sign-documents/add-digital-sign.html"
---

# 创建或注册签名用数字身份证

区分含私钥的 PKCS#12 身份文件与公开证书，配置签名身份。

1. 打开`Acrobat > 首选项`（Windows `菜单 > 首选项`）的**签名 > 身份与可信任证书 > 更多**。选**数字身份证**，点**添加数字身份证**图标。

2. 已有身份选**文件**，浏览到 PKCS#12 文件（`.p12` 或 `.pfx`），输入密码后完成。硬件令牌选**连接到此计算机的设备**。

![PKCS#12 → .p12 / .pfx · 数字身份证 → 证书和私钥 · 公钥证书 → 验证签名](./assets/digital-ids.svg)

3. 自签名选**我要立即创建新数字身份证**。选择存储位置，填写身份信息并选择密钥算法。文件型身份证需设密码。自签名身份的可信度需要另行核实。

4. 在`所有工具 > 使用证书 > 数字签名`选已注册的身份证。公开证书能用于验证，单靠它没有签名所需的私钥。只向验证者提供公开证书。
