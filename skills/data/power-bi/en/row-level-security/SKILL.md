---
name: power-bi-row-level-security
title: "Static and dynamic row-level security"
description: "Define model roles, test a user principal name and assign service members."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["RLS", "Manage roles", "View as roles", "USERPRINCIPALNAME"]
sources:
  - title: "Row-level security (RLS) with Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/enterprise/service-admin-rls"
  - title: "Active vs inactive relationship guidance | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/relationships-active-inactive"
  - title: "Row-level security (RLS) guidance in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/rls-guidance"
---

# Static and dynamic row-level security

A role expression keeps rows where the expression evaluates to true. Active relationships propagate that restriction.

1. Open **Modeling → Manage roles**. Create a role, select a dimension and choose **Switch to DAX editor**.

2. For a fixed slice enter `[IsPublic] = TRUE()` on the dimension. Check that its key filters the fact table in the active direction.

![Dynamic row visibility](./assets/controls.svg)

3. For owner-based access use `[OwnerUPN] = USERPRINCIPALNAME()` on the table containing ownership. Match sign-in names, including their domains.

4. Use **Modeling → View as**. In the role dialog, select the dynamic role and enter a test UPN for another user. A user with no matching row should see none.

5. After publishing, assign members under semantic model **Security**. Roles combine by union. Workspace Viewers are subject to RLS, while Contributors, Members and Admins bypass it.
