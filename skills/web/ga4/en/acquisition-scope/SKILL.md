---
name: ga4-acquisition-scope
title: "User acquisition versus traffic acquisition"
description: "Choose First user or Session dimensions when a returning visitor changes channels."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Reports", "Acquisition", "User acquisition / Traffic acquisition"]
sources:
  - title: "User acquisition report"
    url: "https://support.google.com/analytics/answer/12922540?hl=en"
  - title: "Traffic acquisition report"
    url: "https://support.google.com/analytics/answer/12923437?hl=en"
---

# User acquisition versus traffic acquisition

**Reports → Acquisition → User acquisition / Traffic acquisition**

1. If the topic is missing, look for the report by name using Analytics search. The **Life cycle** and **Business objectives** collections arrange reports differently.

2. In **User acquisition** open the first column and select **First user source / medium**. Read New users to identify where users first arrived.

3. In **Traffic acquisition** choose **Session source / medium**. Read Sessions and Engaged sessions to include returning traffic.

![Visit 1 → Organic Search → First user · Visit 2 → Email → Session · Purchase on visit 2 → First user → Search → Session → Email](./assets/acquisition-scope.svg)

4. A visitor first arrives via search and buys on an email return. Grouping the purchase by first user retains search. Session grouping places that visit under email.

5. Use identical dates and select the same event in **Key events**. Compare the grouping, keeping in mind one user can generate many sessions.
