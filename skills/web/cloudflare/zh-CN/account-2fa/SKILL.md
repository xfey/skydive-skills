---
name: cloudflare-account-2fa
title: "仪表板双重身份验证与恢复"
description: "注册 TOTP 或 WebAuthn 并保留帐户恢复方式。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["2FA", "WebAuthn", "TOTP", "备用代码"]
sources:
  - title: "Cloudflare Docs · Two-factor authentication"
    url: "https://developers.cloudflare.com/fundamentals/user-profiles/2fa/"
  - title: "Cloudflare Docs · Passkeys"
    url: "https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/passkeys/"
---

# 仪表板双重身份验证与恢复

**我的个人资料 → 身份验证 → 双重身份验证 → 设置**

注册 TOTP 或 WebAuthn 并保留帐户恢复方式。

- 打开个人资料并按提示验证身份。已有配置选管理。帐户成员角色不会代为注册个人验证器。

- 选择移动应用身份验证并添加，用验证器扫描二维码，输入当前 TOTP。验证失败时检查自动校时。

- 在安全密钥身份验证中添加 WebAuthn 安全密钥或 Touch ID、Windows Hello 等内置验证器。按系统提示操作并命名设备。

![TOTP 应用 → 当前验证码 → 第二因素 / WebAuthn → 设备确认 → 第二因素](./assets/diagram.svg)

- 离线保存显示的备用代码，与注册设备分开存放。每个恢复码只能用一次。重新生成会替换整组旧码。

- 先注册第二把安全密钥并在另一浏览器会话测试登录，再移除旧因素。受保护应用的 Zero Trust Access 通行密钥需另行配置。
