---
name: github-web-repository-roles
title: "Collaborators, teams and repository roles"
description: "Grant the appropriate repository role and trace access inherited from teams."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collaborators & teams", "Read", "Triage", "Write", "Maintain", "Admin"]
sources:
  - title: "GitHub Docs · Inviting collaborators to a personal repository"
    url: "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository"
  - title: "GitHub Docs · Managing teams and people with access to your repository"
    url: "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-teams-and-people-with-access-to-your-repository"
  - title: "GitHub Docs · Repository roles for an organization"
    url: "https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization"
---

# Collaborators, teams and repository roles

1. For a personal repository open **Settings → Collaborators → Add people**. Choose a user and send the invitation. Acceptance grants collaborator write access.

2. In an organization repository open **Settings → Collaborators & teams → Manage access**. Use **Add people** or **Add teams** and select a role.

3. **Read** allows viewing and discussion. **Triage** adds issue and PR management, such as labeling and closing, without granting code pushes.

![Read / Triage → Browse / manage issues · Write / Maintain → Push / manage repository · Admin → Sensitive settings and access](./assets/repository-roles.svg)

4. **Write** permits code contributions and merging subject to rules. **Maintain** adds repository management while excluding sensitive or destructive operations.

5. **Admin** can manage access, rules and destructive settings. Change a direct grant from its **Role** dropdown or choose **Remove**.

6. Inspect **Mixed roles** before lowering access. Team membership or organization base permissions can preserve a higher role. Edit inherited team access at the parent.
