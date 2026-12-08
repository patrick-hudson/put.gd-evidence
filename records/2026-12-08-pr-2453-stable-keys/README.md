# PR #2453 real-desktop acceptance

Tested 2026-12-08. Candidate: `0b16f2063b13a723562995e60b623d1e648e4033`, clean tree `59111434a2d8e9c85978526e0d598585d6afd36e`, version `26.1208.8332-dev+g0b16f2063b13`. Every running candidate was verified through `putgd-cli diagnostics` before acceptance. Packages came from successful candidate CI run 48131757778. Published baseline: `v26.1208.8157-nightly`, commit `597cde2597912daf2efaf04ffa93e30661c77a99`, clean tree `d7063b12da63015038b0779aba13ea46f267ee69`. Full compiled identities are in build-identities.json.

No app code was changed, no PR branch was pushed, and no merge was performed. Synthetic payloads and a private loopback HTTP receiver were used; no user storage, credentials or remote objects were involved.

| Row | Result | Actual observation |
| --- | --- | --- |
| A1: Omarchy defaults | PASS | Omarchy 4.6 / Hyprland 0.57.2, fresh omarchy-hyprland-20261206 overlay on m74, native Arch package. Exactly one bind each: Region Ctrl+Shift+1, Window Ctrl+Shift+2, Desktop Ctrl+Shift+3. |
| A2: Settings hotkey change and press | PASS | ui.hotkeys set, Settings' own save path, changed Region to Ctrl+Shift+4. Old Region bind disappeared; exactly one new bind remained. Real VNC Ctrl+Shift+4 opened the selector, a drag selected the region, and the app reported Saved locally. |
| A3: Click highlights | PASS with lifecycle clarification | Clicked Draw a ring at each click in Capture settings. With clickHighlights:true on an actual recording, three put.gd: click highlight binds appeared, mouse:272/273/274. Cancelling removed all three; checkbox was turned off. The preference alone installs no mouse binds, by design; they belong to an active recording. An earlier prepare with the CLI default false correctly installed none. |
| A4: Restart | PASS | Normal quit cleared the runtime binds; restart registered exactly one bind per action, including changed Ctrl+Shift+4. No duplicate or orphan. |
| A5: Upgrade/adoption | PASS | Started verified published nightly with the saved keys, observed its three binds, installed candidate, abruptly stopped the exact old resident PID to preserve its runtime binds and removed its own stale socket. Verified those old binds still existed before candidate launch. Candidate adopted the same three descriptions/chords without duplicates. This explicitly tests orphan adoption; normal quit/restart was tested separately. |
| B: GNOME recording bar | PASS | Physical f44, Fedora 44 RPM, GNOME/Mutter 50.6 Wayland. System putgd@put.gd extension ACTIVE, AppIndicator ACTIVE and StatusNotifierWatcher host registered. Reloaded GNOME after package changes. Candidate extension SHA-256 a8a9243f2b4ddfa1f21c5cffd83d401c8e50203ce1d37667069f6dcd2533fc23. Actual ShowRecordingFrame payload contains bar on ready, recording and paused frames. Bar stayed above the fullscreen synthetic cover and later above Settings, placed outside the selected region as on nightly. Real bar clicks started, paused, resumed and stopped both builds. Exported 960x540 candidate video had uniform magenta frame statistics (YMIN 105, YMAX 106); no bar pixels. Nightly exported at the same dimensions. |
| C: Settings and History | PASS with API correction | Opened Settings by real tray menu on f44 and ui.show view=settings. ui.settingsPage show selected General, Output, Shortcuts and Errors, each reporting current:true; screenshots verify the visible pages. Lowercase page values and a page parameter to ui.show are not this API, and were refused. Coordinator approved using documented keys. History's Copy link reported Stored link copied. Clicked a failed row's Retry upload; retry dispatched and, once the loopback fixture response length was corrected, the row reached Shared link. No app failure was attributed to the fixture's HTTP 500 or truncated-response trials. |
| D: Annotated before/after recording line | BLOCKED as a demonstration of change; paired pictures completed | Physical k72, Kubuntu 26.04, Plasma/KWin 6.6.6 Wayland, native DEBs. Both builds show the separate Recording line with four active operations. Tested recording first, recording fourth after three uploads, and the refined case: first upload Recording notes.png, two test.png uploads, then recording fourth. The displayed upload lines contain only phase and byte progress, never the filename, so the named file does not stage the text-overlap condition. Both annotated pictures truthfully highlight the Recording line already present. No missing line or visual delta was fabricated. |

## Pictures

- [Published nightly](tooltip-before.png)
- [Candidate](tooltip-after.png)

Both images are crops and annotations made by put.gd's own editor through editor.open/apply/saveCopy. The same physical desktop, synthetic backdrop, 640x360 recording region, three 69-byte loopback uploads and hover position were used. The upload named Recording notes.png was started first, followed by two test.png uploads; recording was started fourth. diagnostics reported four active operations on each build. Slow loopback responses held the uploads in progress. No mock application observations were injected.

The expected overlap cannot be caused by an uploaded filename in this scenario: nightly activityLine (TrayController.cpp, lines 121-147) formats the phase and transfer counts/bytes without the name. Source inspection explains the measured parity; it is not substituted for the screenshots.

## GNOME marker and host facts

candidate-frame-payload.log is a narrowly filtered session-bus monitor of ShowRecordingFrame. Every observed candidate frame names bar. The extension uses frame.bar when present and its legacy title when absent. There is no dedicated fallback-to-title log message, so absence of such a line is not claimed as proof. The optional old-resident/new-extension fallback experiment was not run.

On f44 the tooltip did not appear during repeated hover/re-entry with four active operations, despite the active tray host and extension. Root cause was not established. On Omarchy the actual installed Tray.qml defines trayTooltip(item) as item.tooltipTitle || item.title || item.id, omitting tooltipDescription; it displayed Uploading only. These are host observations, not row D evidence. Plasma rendered the full description for D.

## Harness corrections and cleanup

Failed setup attempts were preserved privately before corrections: the f44 cover initially exited at control-input EOF (precheck refused with zero coverage); a held FIFO corrected it and coverage passed at 1.0. The first Omarchy launch refused an unpinned port before boot; a new pin file remapped the golden's existing trusted key. A private runtime hid Hyprland's IPC socket, so the guest was restarted with its native runtime and short checked Unix socket paths (session.sock 33 bytes). All candidate tests used the corrected native route.

The Omarchy guest run aa71a356-33e6-471c-8198-9cc67e787136 was stopped and retired with lab.py's guarded cleanup, verified completion evidence and the canonical images root. disk.qcow2 was removed; the golden was preserved. Its wall entry and tunnel were removed. guest-retire-final.log preserves the completed receipt.

f44 was restored to its original repository package 26.1207.8148~nightly and GNOME was reloaded. k72 was restored to its original 26.1208.8157~nightly package. All owned residents, recording helpers, fixtures and receiver/monitor processes were stopped. The lock tool's cleanup checks passed and both physical locks were released; receipts are included. No physical desktop lock or quiet lease was taken on m74 for the disposable VM. No quiet leases were taken anywhere.

Full private attempts, scripts and receipts remain at /home/patrick/work/pr2453-acceptance on the workstation and ~/work/p2453 on the used hosts, outside source exports. Source checkout remained clean. The evidence publishing tool requires a date-prefixed record name, so it normalizes the requested pr-2453-stable-keys basename to 2026-12-08-pr-2453-stable-keys.
