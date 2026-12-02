# Share as one page — touched-rows final-head recheck (#2217)

**PASS: all six rows on d69 (Debian 13, native KDE Plasma Wayland), December 2, 2026.** [PR #2217](https://github.com/patrick-hudson/put.gd-desktop/pull/2217), head `49faf54f7c2e86c92c71fe446d48e51f9e10704c`, [CI run 46868796159](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46868796159) (success). Installed the `release-native-debian13` DEB from that run, as a user would, using apt. Package `26.1202.7880~dev+g17528fa3c086`, built from merge commit `17528fa3c086db8832bf2cd1cd8a2d3f19118b65`, git tree `377391e890654f1cf94fa4362439dcf7975abce1`; [build provenance](build-info.json). The installed CLI verified that exact commit on every fresh resident start. Live native session `KDE`, `wayland`, `wayland-0`, display `:0`; remained on the display wall. Every isolated resident socket was preflighted: 40 UTF-8 bytes, below 107. Only synthetic content in a new isolated S3 prefix per fresh run, live key set 2 in session-only mode. No product-code changes or PR pushes.

## Results, native composer

| Row | Native result | Receipts and pictures |
|---|---|---|
| 1. Composer recovery (three items, reorder, captions, cover, cancel, share again) | PASS | [First cover decision](row1/shots/row1-redact.png), [second prompt and cancel](row1/shots/row1-cancel.png), [restored composer](row1/shots/row1-restored.png), [draft order, captions and retained cover hash](row1/shots/row1-restored.json), [share again](row1/shots/row1-final.json), [recipient CLI byte/order readback](row1/shots/readback.json). Two synthetic sensitive items deliberately exercise the case where a cover exists before cancellation. The first cover's SHA-256 stayed identical; the remaining original non-sensitive item stayed byte-exact; the second sensitive item was covered on the next Share. |
| 2. Discard and concurrent addition | PASS | [Confirmed empty](row2/shots/row2-empty.json), [empty composer](row2/shots/row2-empty.png), [real confirmation open](row2/shots/question-visible.png). Added the third item via `page.addToDraft` while the real modal was open, then clicked Discard. [Conflict receipt](row2/shots/row2-conflict.json), [resulting composer](row2/shots/row2-after.png): all three IDs remained and the composer said “The draft changed. Check it, then discard it again.” |
| 3. Edit as new page | PASS | [Original page](row3/shots/row3-original.json), [Edit as new page composer](row3/shots/row3-edit.png), [new page](row3/shots/row3-new.json), [old page unchanged](row3/shots/row3-final.json). Fetched both real pages with CLI open: [old](row3/shots/readback-old.json), [new](row3/shots/readback-encrypted.json), [remote captions](row3/shots/remote-captions.json). All three item hashes are unchanged (including covered copy); only the intended caption changed on the new encrypted page. |
| 4. Draft edited during a share | PASS | 40 MiB synthetic byte file; original caption admitted, then the item added to the next draft and caption edited while operation phase was `uploading`, state `running`, before and after the caption edit. [Concurrent edit receipt](row4/shots/row4-final.json), [draft picture](row4/shots/row4-new-draft.png), [shared snapshot](row4/shots/row4-share.json), [recipient CLI readback](row4/shots/row4-remote.json): new draft retained “Newer caption,” the uploaded page's actual manifest has “Admitted caption” and its file SHA-256 matches the source. |

## Results, recipient browsers (headed, native desktop)

| Row | Firefox 159.0, 1100 px | Firefox 159.0, 390 px | Chrome for Testing 159.0.8154.6, 1100 px | Chrome for Testing 159.0.8154.6, 390 px |
|---|---|---|---|---|
| 5. Encrypted S3 page from row 3 | [PASS](row5/shots/encrypted-firefox-1100.json) · [picture](row5/shots/encrypted-firefox-1100.png) | [PASS](row5/shots/encrypted-firefox-390.json) · [picture](row5/shots/encrypted-firefox-390.png) | [PASS](row5/shots/encrypted-chrome-1100.json) · [picture](row5/shots/encrypted-chrome-1100.png) | [PASS](row5/shots/encrypted-chrome-390.json) · [picture](row5/shots/encrypted-chrome-390.png) |
| 6. Ordinary encrypted single-file PNG (not a page) | [PASS](row6/shots/ordinary-firefox-1100.json) · [picture](row6/shots/ordinary-firefox-1100.png) | Not requested | [PASS](row6/shots/ordinary-chrome-1100.json) · [picture](row6/shots/ordinary-chrome-1100.png) | Not requested |

Every cell opened the actual live HTTPS link in a headed browser, clicked each Download, and compared downloaded bytes by SHA-256. Row 5 verified the exact order and captions, including the new caption and the unchanged cover; the corresponding `-covered.png` pictures show the downloaded covered image's pixels. Row 6 checked the ordinary encrypted link's single Download, not a page link. Browser screenshots show web content only, not the address bar or link keys. The app's native screenshots show synthetic data only, with no credential reveal.

## Harness correction (not a product failure)

Row 2 initially tried `ui.page add` without opening the composer. Exact output (exit 1):

```
ui.page add
ui.page failed: ui_view_closed Open Share as one page before driving it.
```

Corrected the harness to call `ui.page open` first and retried against the same isolated source items. Both discard checks passed. No product failures observed. The [test driver](driver.py) is an adaptation of the earlier final recheck harness, with that correction and the touched-row stages. The browser runtime was installed in an isolated venv; no desktop packages were changed.

## Cleanup

All five isolated test prefixes checked independently after History deletion and profile removal: zero current objects and zero incomplete multipart uploads. No bucket policy or versioning modified. No keyring entries were created (credentials mode session, values read only in-process).

| Rows | History cleanup | Independent S3 list |
|---|---|---|
| 1 | [6 records, no failures](row1/shots/cleanup.json) | [0/0](row1/shots/prefix-cleanup.json) |
| 2 | [4 records, no failures](row2/shots/cleanup.json) | [0/0](row2/shots/prefix-cleanup.json) |
| 3 and 5 | [6 records, no failures](row5/shots/cleanup.json) | [0/0](row5/shots/prefix-cleanup.json) |
| 4 | [2 records, no failures](row4/shots/cleanup.json) | [0/0](row4/shots/prefix-cleanup.json) |
| 6 | [1 record, no failures](row6/shots/cleanup.json) | [0/0](row6/shots/prefix-cleanup.json) |

Row 3 resident quit before release; its private run and test objects were kept solely for row 5, which took a separate lease next, reopened the same isolated resident, reloaded only session credentials and opened the exact edited page from row 3. Cleanup immediately followed row 5. The resident and both browsers were stopped; isolated configuration/data/runtime, browser profiles, browser tool venv and copied test package were removed. d69 was initially config-only (no putgd package installed), and was returned to config-only after each row. Final `dpkg -l` confirms `rc putgd 26.1202.7880~dev+g17528fa3c086`; no candidate remains installed. Both isolated paths `~/work/t2217` and `/run/user/1000/pt2217` absent. Preexisting signer process and cache were left untouched.

Six separate `--verified-clean` desktop releases (row 5 directly after row 3 so that it could test the same page):

- [1: 11:34:47Z](leases/2026-12-02T11-34-47Z-release.json)
- [2: 11:36:09Z](leases/2026-12-02T11-36-09Z-release.json)
- [3: 11:37:15Z](leases/2026-12-02T11-37-15Z-release.json)
- [5: 11:38:12Z](leases/2026-12-02T11-38-12Z-release.json)
- [4: 11:39:54Z](leases/2026-12-02T11-39-54Z-release.json)
- [6: 11:40:45Z](leases/2026-12-02T11-40-45Z-release.json)

[Browser setup quiet lease release](leases/2026-12-02T11-36-53Z-quiet-release.json). Desktop and quiet leases free at completion, well before 12:15 UTC. Evidence transferred over pinned SSH; rows 2–6 have verified host-side transfer checksums, row 1 has a local retention checksum following the successful SCP.
