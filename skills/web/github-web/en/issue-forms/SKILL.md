---
name: github-web-issue-forms
title: "Issue template chooser and form fields"
description: "Offer editable Markdown templates or structured issue forms on New issue."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Issue forms", "ISSUE_TEMPLATE", "Set up templates"]
sources:
  - title: "GitHub Docs · Configuring issue templates for your repository"
    url: "https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository"
  - title: "GitHub Docs · Syntax for issue forms"
    url: "https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms"
---

# Issue template chooser and form fields

1. Open repository **Settings → General → Features → Issues → Set up templates**. Enable Issues first if the option is missing.

2. Choose **Add template → Preview and edit** and click the pencil. Set the name, instructions, default title and labels.

3. Use **Propose changes → Commit changes** for a Markdown template. Contributors can rewrite the prefilled text.

![.md → Prefilled Markdown · .yml → Validated form · config.yml → Chooser options](./assets/issue-forms.svg)

4. For structured fields choose **Code → Add file → Create new file** and name it `.github/ISSUE_TEMPLATE/bug.yml`. Set `name`, `description` and a `body` list.

5. Use `type: textarea` for long text or `type: dropdown` for choices. Supply `attributes.label` and set `validations.required` to `true` for mandatory input.

6. Merge into the default branch and open **Issues → New issue**. In the same directory `config.yml` controls blank issues via `blank_issues_enabled`.
