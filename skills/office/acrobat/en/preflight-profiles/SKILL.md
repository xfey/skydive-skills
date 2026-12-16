---
name: acrobat-preflight-profiles
title: "Custom Preflight profiles and reports"
description: "Group production checks, associate fixups and distribute the rules separately from inspection results."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Preflight", "Profiles", "Reports", "KFP"]
sources:
  - title: "Preflight profiles (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/preflight-profiles-acrobat-pro.html"
  - title: "Correcting problem areas with the Preflight tool (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/correcting-problem-areas-preflight-tool.html"
  - title: "Preflight reports (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/preflight-reports-acrobat-pro.html"
---

# Custom Preflight profiles and reports

Group production checks, associate fixups and distribute the rules separately from inspection results.

1. In `All tools > Use print production > Preflight > Profiles` select a close match and choose **Options > Duplicate Profile**. Name the copy by output condition and use **Edit**. A protected original may require an unlocked copy.

2. Choose checks for fonts, image resolution and color spaces. Set the threshold and severity for each condition. A warning records a concern without giving it the same severity as a production error.

![Profile → Checks + fixups · Rules → .kfp · Results → PDF report](./assets/preflight-profiles.svg)

3. Under **Custom fixups** add only corrections required for that profile. **Analyze** reports conditions. **Analyze and fix** can rewrite matching objects. Run the latter on a copy and check the resulting file again.

4. Use **Results > Options > Create Report** to save findings as PDF, XML or text. A layered PDF report can isolate each failed condition. **Options > Export Preflight Profile** saves reusable rules as a KFP file. Another installation can load it with **Import Preflight Profile**.
