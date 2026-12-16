---
name: powertoys-backup-settings
title: "Back up and restore PowerToys settings"
description: "Select the backup folder, identify the latest configuration and restore a specific snapshot."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["General settings", "Back up & restore", "PTB"]
sources:
  - title: "General settings · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/general"
  - title: "SettingsBackupAndRestoreUtils.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/SettingsBackupAndRestoreUtils.cs"
---

# Back up and restore PowerToys settings

Select the backup folder, identify the latest configuration and restore a specific snapshot.

1. Open **PowerToys Settings > General > Back up & restore**. Use **Select folder** beside **Location** to choose a writable backup directory.

2. Choose **Back up**. PowerToys writes a `settings_*.ptb` archive. If settings match the last backup, it can skip creating a duplicate.

3. Select **Refresh** and inspect **Backup information** for source, date, filename and whether the current settings differ.

![Location — Select folder → Back up — settings_*.ptb → Restore — Latest in folder](./assets/diagram.svg)

4. Restore uses the latest backup in the selected location. For an older snapshot, copy only that archive into a separate folder, keeping its filename, and select that location.

5. Choose **Restore** to replace saved settings. PowerToys restarts if required. Hosts file backups have a separate location under **Hosts File Editor**.
