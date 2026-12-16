---
name: power-bi-publish-workspace
title: "Publish to a workspace and replace a semantic model"
description: "Distinguish local model publication, connected reports and service-side refresh."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Publish", "Workspace", "Semantic model", "Power BI service"]
sources:
  - title: "Publish semantic models and reports from Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-upload-desktop-files"
  - title: "Row-level security (RLS) with Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/enterprise/service-admin-rls"
  - title: "Configure incremental refresh and real-time data | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-configure"
---

# Publish to a workspace and replace a semantic model

Publishing a local model sends both its definition and its report to a Power BI service workspace.

1. Save changes, sign in to Desktop and choose **Home → Publish**. Search for the destination workspace and choose **Select**.

2. Open the resulting report link. A local Import file creates a report and semantic model. A report connected live to a published model reuses that model.

![Publishing a local model](./assets/controls.svg)

3. For imported data configure service credentials and a gateway where needed. Set refresh on the semantic model so new source rows arrive after publication.

4. For role-filtered models assign users under model **Security**. Workspace access and role membership serve different purposes.

5. Republishing under the same name can replace the model. Review dependent reports in the impact prompt because renamed or removed fields can break their visuals.
