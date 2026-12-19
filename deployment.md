# Deployment: WLED dashboards

The active scripts are stored on `\\192.168.178.41\projekte\python\pm2`.
The current `start_gui.py` expects the Windows path
`S:\shares\Projekte\python\pm2` to resolve to that folder.

On the Linux development machine the share is mounted permanently via
`/etc/fstab` (systemd automount, credentials in `/etc/smb-credentials-nas`),
so the runtime folder is `/mnt/projekte/python/pm2`.

## Repository-to-runtime mapping

| Repository file | Runtime file | Purpose |
|---|---|---|
| `start_gui.py` | `start_gui.py` | Launches and watches both dashboards |
| `Display_Aussen_001.py` | `wled_128x64_display_247.py` | 128x64 display at `192.168.178.247` |
| `wled_128x64_display_43.py` | `wled_128x64_display_43.py` | 64x32 display at `192.168.178.43` |
| `mqtt_source.py` | `mqtt_source.py` | Shared MQTT data source |
| `0_clock_bold.wbf` | `0_clock_bold.wbf` | Custom clock font used by the 64x32 dashboard |
| `create_clock_bold_wbf.py` | `create_clock_bold_wbf.py` | Source generator for the custom font |

`wled_128x64_display_247.py` and the older runtime filename
`wled_128x64_display_03.py` were identical when these sources were synchronized.
The launcher currently starts `_247.py` and `_43.py`.

## Deployment procedure

1. Make and retain changes in the repository source files.
2. Copy changed files to the matching runtime names in
   `\\192.168.178.41\projekte\python\pm2`.
3. Verify that each copied source/runtime pair has the same SHA-256 hash.
4. The launcher detects changes to dashboard scripts and restarts the affected
   process. Changes to `mqtt_source.py` or the font asset are not watched
   directly; restart the affected dashboard from the launcher after deploying
   those files.

Python source files in this repository use LF line endings. Preserve the
repository file bytes when deploying so the post-deployment SHA-256 hashes
match.
