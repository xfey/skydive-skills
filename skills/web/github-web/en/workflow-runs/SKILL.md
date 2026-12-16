---
name: github-web-workflow-runs
title: "Filter runs and dispatch a workflow"
description: "Locate a run by event, branch and status or launch a new run with inputs."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Actions", "Run workflow", "workflow_dispatch", "Branch"]
sources:
  - title: "GitHub Docs · Viewing workflow run history"
    url: "https://docs.github.com/en/actions/how-tos/monitor-workflows/view-workflow-run-history"
  - title: "GitHub Docs · Manually running a workflow"
    url: "https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow"
---

# Filter runs and dispatch a workflow

1. Press `g a` or open **Actions**. Select a workflow in the left sidebar to narrow **All workflows** to one definition.

2. Use **Branch**, **Event** and **Status** above the list. For example combine `branch:main event:push status:failure` in the run filter.

3. Open a run title to see the triggering commit, job graph and conclusion. Return to the named workflow for a fresh dispatch.

![Branch · main → Select ref · Event · workflow_dispatch → Manual runs · Status · Failure → Failed runs](./assets/workflow-runs.svg)

4. **Run workflow** requires write access and a workflow on the default branch with the `workflow_dispatch` trigger.

5. Click **Run workflow → Branch** and select the branch whose workflow revision should run. Fill the text, choices and checkboxes declared as inputs.

6. Click **Run workflow** inside the form. Find the new entry by the `workflow_dispatch` event. A re-run instead reuses the original revision.
