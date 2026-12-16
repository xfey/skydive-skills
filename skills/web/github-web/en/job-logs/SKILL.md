---
name: github-web-job-logs
title: "Job log search, timestamps and line links"
description: "Search expanded steps, share an exact log line and retrieve raw output."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Actions", "Search logs", "Timestamps", "Raw logs"]
sources:
  - title: "GitHub Docs · Using workflow run logs"
    url: "https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs"
  - title: "GitHub Docs · Re-running workflows and jobs"
    url: "https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs"
---

# Job log search, timestamps and line links

1. Open **Actions → workflow → run → Jobs** and choose the job or matrix variant. Use **Latest** to switch attempts first if necessary.

2. Expand a step by its chevron. Failed steps normally open automatically. Compare the durations beside neighboring steps.

3. **Search logs** searches only expanded steps. Expand setup and cleanup too when tracing an earlier occurrence.

![Latest → Choose attempt · Search logs → Expanded steps · Line number → Shareable URL](./assets/job-logs.svg)

4. Open the log gear menu and choose **Show timestamps** for per-line times. Use **View raw logs** in the log options for unformatted output.

5. Click a line number and copy the address bar URL. Recipients need repository access and the log must still be retained.

6. Choose **… → Download log archive** for stored logs. For a partial re-run, earlier successful jobs may require an earlier attempt’s archive.
