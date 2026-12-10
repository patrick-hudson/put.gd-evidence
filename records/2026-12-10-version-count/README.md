# Anonymous version count: Settings row and live /versions page

Pictures for put.gd-desktop #2505 and put.gd-site #48 and #49.

## Settings row

- **File:** `settings-version-count-dark.png`
- **Rendered from:** put.gd-desktop branch `feat/version-count-telemetry` (f93b14eae plus the catalog shot), on aurora-amd. The renderer was `putgd-ui-catalog`, dark scheme, offscreen, in the catalog step that simulates a supported release build.
- **What it shows:** Settings → General → Updates.
  - The new **Send an anonymous version count** switch, on by default.
  - **What the count sends**, expanded, with the exact list of what is sent and not sent.
  - The outline marks the new rows.
  - The picture is cropped to the Updates card. The catalog step it comes from also shows an unrelated "Settings changed elsewhere" banner, which is cut off.

## Live /versions page

- **File:** `app-put-gd-versions-live.png`
- **Captured:** https://app.put.gd/versions at 2026-12-10 04:05Z, right after the Terraform apply of put.gd-site main 1cd7d04 and after the test counter was deleted.
- **What it shows:** every count is 0 and each channel says "No installs on this channel checked in". There were no console errors.
- **What was checked live just before:** POST through app.put.gd returned 204; a development version returned 400; a version newer than the feed returned 422; an unsigned direct call to the function URL returned 403; GET returned valid JSON.
