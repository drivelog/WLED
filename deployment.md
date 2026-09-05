# Deployment: 128x64 WLED dashboard

Apply this procedure to every future change of the dashboard until the user
explicitly replaces it with an improved process.

1. Edit and retain the source file in this repository:
   `Display_Aussen_001.py`.
2. Deploy it to the active runtime location:
   `P:\python\pm2\wled_128x64_display_03.py`.
3. Verify that source and deployed file have identical SHA-256 hashes.
4. When `mqtt_source.py` is changed for this dashboard, deploy it too to:
   `P:\python\pm2\mqtt_source.py`, and verify its SHA-256 hash as well.

The dashboard launcher observes the runtime Python file and restarts the
display process after a deployed change.
