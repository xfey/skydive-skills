---
name: github-web-rerun-jobs
title: "Re-run failed jobs and enable debug logs"
description: "Choose retry scope, preserve the original revision and compare attempts."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Re-run jobs", "Debug logging", "Latest"]
sources:
  - title: "GitHub Docs · Re-running workflows and jobs"
    url: "https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs"
  - title: "GitHub Docs · Enabling debug logging"
    url: "https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging"
---

# Re-run failed jobs and enable debug logs

1. Open **Actions → workflow → run** with write access. Retries are available for up to 30 days after the initial run.

2. Choose **Re-run jobs → Re-run all jobs** to repeat every job, including successful jobs with side effects.

3. **Re-run failed jobs** repeats failures and their dependent jobs. For a single job use the re-run icon beside its name under **Jobs**.

![Re-run all jobs → Whole workflow · Re-run failed jobs → Failures and dependents · Job retry → One job and dependents](./assets/rerun-jobs.svg)

4. Select **Enable debug logging** to include runner diagnostics and verbose step output for this attempt. Confirm **Re-run jobs**.

5. The original SHA, ref and triggering user’s privileges apply. A retry will not pick up a fix committed later.

6. Open **Latest** beside the run name and select an earlier attempt to compare the same step before and after the retry.
