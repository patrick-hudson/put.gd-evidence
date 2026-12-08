# Imgur uploads through Flatpak Firefox on Aurora (#2419)

Live proof that put.gd's Imgur worker drives **Firefox installed with Flatpak** (Flathub
`org.mozilla.firefox` 161.0.1, system installation) on aurora-amd, Aurora (Fedora 45 Atomic,
Plasma 6.8 Wayland), where it is the only browser installed. 2026-12-08, 14:01 and 14:38 UTC
(08:01 and 08:38 CST), under aurora-amd's desktop lock, released clean.

## 1. Probe (14:01 UTC)

[flatpak_bidi_probe.py](flatpak_bidi_probe.py), standard library only:
`flatpak run org.mozilla.firefox --headless --no-remote --new-instance --profile ~/.var/app/org.mozilla.firefox/putgd-probe/profile --remote-debugging-port=0`.
WebDriver BiDi listened on `ws://127.0.0.1:<port>` within 0.7 s, the host's `session.new`
succeeded, `input.setFiles` with an image under `~/.var/app/org.mozilla.firefox/` succeeded and the
page read its 75 bytes, and imgur.com/upload loaded. Ending the process group left no process.
It works because the application shares the network namespace (`shared=network`) and its own
`~/.var/app/<id>` folder is readable inside the sandbox.

## 2. put.gd worker (14:38 UTC)

`putgd-imgur-worker` built from branch `feat/imgur-flatpak-firefox` (on PR #2417 head
`59882c3bf`) in aurora's `putgd-build` toolbox, run on the host. Settings `account: anonymous`,
`browser: auto` (no path given). [Trace](live-run.jsonl), delete keys `[redacted]`;
[driver](flatpak_run.py).

| Step | Result |
| --- | --- |
| `detectBrowsers` | `{"flatpak":"org.mozilla.firefox","kind":"firefox","path":"/var/lib/flatpak/exports/bin/org.mozilla.firefox"}` |
| `testUpload` | `lkubc9h.png` uploaded, read back 200 PNG 32×32, image and album deleted |
| `upload` | `https://i.imgur.com/VOOgjAa.png`, album `4rXe6RM` |
| Fetch | 200 `image/png` |
| `remove` | checkpoints `delete_intent` → `done`, `albumDeleted: true` |
| Gone | `VOOgjAa.png` and `lkubc9h.png` 302 → `removed.png`; album `4rXe6RM` 404 from the API |

Afterwards `~/.var/app/org.mozilla.firefox/putgd/` is mode 0700 and empty (each run's folder
removed), and no browser or worker process was left.
