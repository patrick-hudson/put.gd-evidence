# Share as one page #2179: corrected composer and desktop acceptance

CI run [46614363955](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46614363955) completed successfully. PR #2220 head `c0485a351de406519bd2beb64e77091f81ed42c5`, built GitHub merge commit `c7ce495e00f6244086d597a1f92881236c2b73b2`, parents e052e871 and c0485a351. Installed packaged build `26.1201.7660-dev+gc7ce495e00f6` (no source-tree build); each host's receipt includes its exact version and build SHA. Native Debian 13 Plasma Wayland DEB on d69, Fedora 44 GNOME Wayland RPM on f44 (AppIndicator ACTIVE and StatusNotifierWatcher host registered on acquisition), Linux Mint 22.3 Cinnamon X11 Ubuntu 24.04 DEB on m74. All used physical displays on the wall. Four synthetic fixtures (large PNG, another PNG, text and short VP8/Opus recording), session-only credentials, uniquely isolated test prefixes.

The [initial acceptance campaign](https://github.com/patrick-hudson/put.gd-evidence/blob/e41bcb5f0d6b1546e71ae99c6fee1fe1e4c753bb/records/2026-12-01-share-page-initial-d69/README.md) tested the original PR #2217 exact CI build, S3 plain/encrypted/passphrase, public B2, WebDAV, SFTP with HTTPS link (all six destinations direct `page.share`, all 24 recipient-browser cells, CLI open, cleanup passed). It also discovered the History API allowlist and page-draft-save defect. The corrected build below rechecks the fixed composer and agent commands, tests the remaining required rows and repeats plain/encrypted recipient checks. No assertion that all six transports were rerun on the new UI-only fix build.

## Row × desktop × destination

| Row / desktop | Destination | Outcome | Receipt (JSON and visual evidence) |
|---|---|---|---|
| 1 d69 Plasma Wayland | S3 plain | PASS | [selection](d69-plain-selection.png), [composer](d69-plain-composer.png), [share](d69/shots/plain-composer-share.json) |
| 1 d69 Plasma Wayland | S3 encrypted | PASS | [composer](d69-encrypted-composer.png), [share](d69/shots/encrypted-composer-share.json) |
| 1 f44 GNOME Wayland | S3 plain | PASS | [selection](f44-plain-selection.png), [share](f44/shots/plain-composer-share.json) |
| 1 f44 GNOME Wayland | S3 encrypted | PASS | [composer](f44-encrypted-composer.png), [share](f44/shots/encrypted-composer-share.json) |
| 1 m74 Cinnamon X11 | S3 plain | PASS | [selection](m74-plain-selection.png), [share](m74/shots/plain-composer-share.json) |
| 1 m74 Cinnamon X11 | S3 encrypted | PASS | [share](m74/shots/encrypted-composer-share.json), [Edit as new visual](m74-edit-as-new.png) (after share, not a second publication) |
| 1/2 initial d69 | S3 passphrase, B2 public, WebDAV, SFTP with link | PASS on initial build | [initial live and browser receipts](https://github.com/patrick-hudson/put.gd-evidence/tree/e41bcb5f0d6b1546e71ae99c6fee1fe1e4c753bb/records/2026-12-01-share-page-initial-d69/shots) |
| 2 d69 recheck | S3 plain | PASS all four browser cells | [Firefox desktop](d69/shots/plain-firefox-1100.json), [Firefox phone](d69/shots/plain-firefox-390.json), [Chrome desktop](d69/shots/plain-chrome-1100.json), [Chrome phone](d69/shots/plain-chrome-390.json), same-named PNGs. |
| 2 d69 recheck | S3 encrypted | PASS all four browser cells | [Firefox desktop](d69/shots/encrypted-firefox-1100.json), [Firefox phone](d69/shots/encrypted-firefox-390.json), [Chrome desktop](d69/shots/encrypted-chrome-1100.json), [Chrome phone](d69/shots/encrypted-chrome-390.json), same-named PNGs. |
| 3 d69 | S3 plain, encrypted | PASS | [plain open](d69/shots/plain-open.json), [encrypted open](d69/shots/encrypted-open.json) |
| 3 f44 | S3 plain, encrypted | PASS | [plain open](f44/shots/plain-open.json), [encrypted open](f44/shots/encrypted-open.json) |
| 3 m74 | S3 plain, encrypted | PASS | [plain open](m74/shots/plain-open.json), [encrypted open](m74/shots/encrypted-open.json) |
| Custom warning d69 | Zipline without deletion URL | PASS blocking and warning text; **FAIL warning visible at default window size** | [state](d69/shots/custom-warning.json), [default size](d69-custom-warning-visible.png), [maximized shows both lines](d69-custom-maximized.png) |
| Refused destination d69 | SFTP no Link address | PASS refusal/eligibility/fallback; **FAIL fallback note visible at default window size** | [state and refusal](d69/shots/refused.json), [default size](d69-refused-default.png), [maximized fallback note](d69-refused-maximized.png) |
| 4 d69 | S3 encrypted page deletion | PASS | [actual confirmation](d69-page-delete-confirmation.png), [remote HTTP 404 and item states unchanged](d69/shots/page-ui-delete.json) |
| 5 d69 | S3 source deletion while plain pages live | PASS | [actual confirmation naming live pages](d69-item-delete-confirmation.png), [item HTTP 404, page HTTP 200, CLI open hashes match](d69/shots/item-ui-delete.json) |
| 6 d69 | S3 old recording | PASS | [disabled History action, tooltip, inspector reason](d69/shots/old-item.json), [visible inspector reason](d69-old-item-inspector.png) |
| 7 d69 | 65 MiB synthetic WebDAV item, S3 page draft | PASS | [blocking line](d69/shots/over-limit.json), [visible line and disabled Share](d69-over-limit.png) |
| 8 d69 | S3 agent commands | PASS, with transient stale inspection noted below | [History sharePage](d69/shots/action-history-sharePage.json), [all action receipts](d69/shots/), [fromDraft full share, inspect, delete, cleared draft](d69/shots/agent-from-draft.json) |
| 9 d69 | S3, WebDAV, custom, refused profile | PASS | [cleanup](d69/shots/cleanup.json), verified-clean desktop lease 09:36:59Z; local synthetic server data purged. |
| 9 f44 | S3 | PASS | [cleanup](f44/shots/cleanup.json), exact original RPM restored, verified-clean desktop lease 09:29:28Z |
| 9 m74 | S3 | PASS | [cleanup](m74/shots/cleanup.json), exact original DEB restored, verified-clean desktop lease 09:32:06Z |

### How the composer and recipient were exercised

Opened History, selected four records, clicked the actual visible **Share as one page** control. Exercised the window itself (via its supported CLI session `ui.page` commands) to move the recording to second, caption first two, title, choose destination, and toggle Encrypt on/off. `ui.page share` produced an uploaded page item, draft cleared; expected clipboard content and notification matched; `putgd-cli open - -o <new folder>` extracted all four original hashes in correct order. On d69 the headed Firefox 159 and Chrome for Testing 159, desktop 1100×800 and narrow 390×780, validated exact order/captions/number-only entries, zoom toggled, video played, per-item downloads hash-matched. No links or keys retained in receipts.

Agent recheck: `open`, `inspect`, `add`, `replaceEarlier`, `move`, `caption`, `title`, `destination`, `encrypt`, `remove` prompt and confirmed, `discard` prompt and confirmed, `removeUnavailable`, `close`, `editPage`, `share` each exercised, with receipt of resulting state. `page.addToDraft` followed by resident `page.draft set` numeric revision, `page.share {fromDraft:true}`, `page.inspect` and prepared/confirmed delete passed. Original `ui.history sharePage` refusal and draft-save `invalid_request` no longer reproduce.

### Findings / failures

1. **Notes clipped at default composer size on Plasma.** Custom uploader note is `This uploader has no deletion URL, so put.gd can't delete the page later.` The blocking line is `Acceptance Zipline (Custom uploader) can't show a page: The link address isn't https. On plain http anyone on the network path could replace the page.` Both in state, Share disabled; only blocking line visible initially, both visible after maximizing. For SFTP refusal, agent `ui.page destination` gives `page_unavailable: That destination can't show pages, or isn't saved.` The destination capability says `Pages need a Link address for this destination.` Composer excludes it and falls back to S3, but fallback note `Acceptance refused (SFTP) can't show a page, so this page goes to Acceptance S3 (S3).` only visible after maximizing (same clipping). Reported coordinator to consider polish.
2. **Transient unavailable state.** Added a separate synthetic upload, deleted its remote object then removed its exact History record. `history.detail` gives `history_not_found`; `page.draft get` gave `available:false, reason:history_removed`. Immediate reopened composer `ui.page open` gave `available:true, shareEnabled:true`; after settling without any draft mutation, `ui.page removeUnavailable` succeeded with `rows:[]`. Initial and eventual receipts retained. User should not see stale data as an admission guarantee; resident correctly saw unavailable.
3. Test harness only: first corrected plain share successfully uploaded and cleared draft, but harness asserted empty draft had `rows` key and raised `KeyError: 'rows'`; adjusted to `.get('rows',[])`, retried and complete receipt passed. Refused-destination setup first read missing optional legacy `captureDefaults` and raised `KeyError: 'captureDefaults'`; supplied correct default object, retried successfully. Neither is product failure; all created uploads are accounted for by cleanup.

### Cleanup receipts

All known test records deleted through exact prepared History IDs and acknowledgements. After final cleanup, exact prefix listings showed:

| Desktop | Prefix | S3 objects | Unfinished multipart | B2 versions |
|---|---|---:|---:|---:|
| d69 | `acceptance/f2179-kde-3e6e241b01/` | 0 | 0 | 0 |
| f44 | `acceptance/f2179-gnome-8cdf099896/` | 0 | 0 | 0 |
| m74 | `acceptance/f2179-cinnamon-28c3bb53c7/` | 0 | 0 | 0 |

Initial d69 prefix also already empty. SFTP/WebDAV/Nextcloud lab containers created on f44 for campaign: `servers.py down --purge` reported “servers stopped and their data removed”; Zipline/Chibisafe/XBackBone `receivers.py down --purge` reported “receivers stopped and their data removed” (including custom test objects without deletion URL). Temporary client password and SXCU files, isolated browser NSS profiles, temporary CA certificate, test profiles and all private resident directories removed. Credentials used session-only, no keyring entries created. Package state restored: no installed putgd on d69; f44 and m74 exact acquire-time `26.1126.7275~nightly`. Evidence copied and SHA-256 transfer manifests verified before scratch removal. No desktop leases owned by this session remain; f44 server quiet leases released with receipts 09:36:06Z, 09:36:54Z and 09:37:09Z. No product repository edits or pushes. No claims of graphical acceptance on untested Aurora or Kubuntu physical machines; three required compositor profiles covered per brief.
