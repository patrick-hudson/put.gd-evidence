# Share as one page — #2276 desktop recheck

Native Debian 13.7, KDE Plasma 6.3.6 and KWin Wayland 6.3.6 on physical d69 (display :0, wayland-0, kernel 6.12.107+deb13-amd64), December 2, 2026. Installed the `release-native-debian13` package from [CI 46901750945](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46901750945) (success). [PR #2217](https://github.com/patrick-hudson/put.gd-desktop/pull/2217) head and #2276 merge: `6de07b3d10190f671fd1a3f40428550d15308f91`. CI's PR merge commit: `f405c0dfea81f93f81dc21446de3e4e52673f601`, second parent that head; package `26.1202.7895~dev+gf405c0dfea81`, [build identity](build-info.json). Resident CLI verified that exact commit at each fresh start. Every isolated UNIX socket preflight: 39 UTF-8 bytes, below 107. Native wall visible throughout; synthetic images and distinct isolated S3 prefixes only; credential values loaded in-process via session mode, no keyring entries.

| Row | Result | Evidence |
|---|---|---|
| 1. Remove during an add | PASS — actual native Remove confirmation, agent adds C while open, then native Remove click. Result exactly B,C. | [Before](row1/shots/before-remove.png), [modal](row1/shots/remove-confirmation.png), [concurrent add](row1/shots/concurrent-add.json), [after](row1/shots/after-remove.png), [exact IDs](row1/shots/row1-final.json) |
| 2. Replace earlier N | PASS — native offer “Replace the earlier 2”; actual click leaves exactly C. | [Offer](row2/shots/replace-offer.png), [after](row2/shots/after-replace.png), [exact ID](row2/shots/row2-final.json) |
| 3. Destination changed after click | PASS via specified session API fallback, not a native click/admission race. Composer showed old destination; captured fingerprint/revision, edited only isolated profile prefix, submitted stale fingerprint at the same revision. `page_draft_conflict`; error says draft changed. Old listing unchanged (three pre-existing synthetic objects), new listing empty, no operation admitted. Original profile restored before cleanup. Composer picture after settings change not proof of native conflict display. | [Before](row3/shots/before-change.png), [API response](row3/shots/row3-final.json), [after settings change](row3/shots/after-change.png) |
| 4. Covered copy could not be saved | PASS — no code changes, synthetic card detected; while real sensitive-text prompt open, obstructed only the covered-copy output subdirectory by creating a regular file there. Redact and upload failed at save; draft marked `covered-copy-lost`, row shows required text, Share disabled and agent Share refused. | [Prompt](row4/shots/cover-prompt.png), [blocked composer](row4/shots/covered-lost.png), [terminal operation + Share refusal](row4/shots/row4-final.json) |
| 5. Delete warnings | PASS — native selection of source item + its live page, confirmation names that page and shows both consequences. Cancel; same four objects (key, size, ETag) remain and both selected History records are uploaded. | [Selection](row5/shots/delete-selection.png), [native confirmation](row5/shots/delete-confirmation.png), [cancelled](row5/shots/delete-cancelled.png), [receipt](row5/shots/row5-final.json) |

Row 3 exact expected refusal: `page_draft_conflict: The page draft changed since it was read. Check it, then share again.`

Row 4 exact intentional fault: `image_job_io: Couldn't save the redacted image for upload. Check free disk space and try again.` Subsequent Share refusal: `control_unavailable: 1 item has no copy left.`

## Harness corrections (not product failures)

The first row 5 assertion incorrectly required `remoteStatus=present` although `not_requested` is the normal state for a successful upload with no deletion requested; the second compared raw list-of-tuples to the JSON-persisted list-of-lists. Both attempts cleaned up, and the third reran from fresh sources, used the same schema as History's available filter, and normalized S3 listing tuples for exact comparison. Original exact outputs:

```
row5-final {"passed": false, "count": 4, "states": ["not_requested", "not_requested"]}
row5-final {"passed": false, "count": 4, "keysUnchanged": false, "states": ["not_requested", "not_requested"], "uploadStates": ["uploaded", "uploaded"]}
```

[First](row5-first-attempt/shots/row5-final.json), [second](row5-second-attempt/shots/row5-final.json) attempts retained, with confirmations/cancel pictures and cleanup receipts. Exact corrected command: `step.sh 5 delete-check` with the [corrected driver](driver.py), after fresh setup and native Cancel. No product code changed.

## Cleanup

Each row (and retry) used an independent profile and prefix; each cleanup removed the synthetic History uploads, independently listed zero objects and zero incomplete multipart uploads, removed the profile/runtime, stopped the resident, and returned package state to config-only (no installed putgd) before verified-clean release. Preexisting signer process and cache preserved. No bucket policy/versioning changes or existing objects touched. Each directory has checksums of transferred pictures and receipts.

| Attempt | History cleanup | Independent S3 empty | Lock release |
|---|---|---|---|
| 1 | [receipt](row1/shots/cleanup.json) | [receipt](row1/shots/prefix-cleanup.json) | [receipt](row1/lease.json) |
| 2 | [receipt](row2/shots/cleanup.json) | [receipt](row2/shots/prefix-cleanup.json) | [receipt](row2/lease.json) |
| 3 | [receipt](row3/shots/cleanup.json) | [receipt](row3/shots/prefix-cleanup.json) | [receipt](row3/lease.json) |
| 4 | [receipt](row4/shots/cleanup.json) | [receipt](row4/shots/prefix-cleanup.json) | [receipt](row4/lease.json) |
| 5 first | [receipt](row5-first-attempt/shots/cleanup.json) | [receipt](row5-first-attempt/shots/prefix-cleanup.json) | [receipt](row5-first-attempt/lease.json) |
| 5 second | [receipt](row5-second-attempt/shots/cleanup.json) | [receipt](row5-second-attempt/shots/prefix-cleanup.json) | [receipt](row5-second-attempt/lease.json) |
| 5 final | [receipt](row5/shots/cleanup.json) | [receipt](row5/shots/prefix-cleanup.json) | [receipt](row5/lease.json) |
