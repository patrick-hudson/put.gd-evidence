# Imgur uploads through Chromium-family Flatpaks on Aurora (#2419)

Live proof that put.gd's Imgur worker drives **Chromium, Chrome, Brave, Edge and Vivaldi installed from Flathub**
on aurora-amd: Aurora (Fedora 45 Atomic, Plasma 6.8 Wayland), Flatpak 1.18.4, all five in the user installation.
2026-12-08, 22:10–22:53 UTC (16:10–16:53 CST). The headless probes ran without a lock. The worker runs ran under
aurora-amd's desktop lock, which was released clean.

Build: `putgd-imgur-worker` from branch `feat/imgur-flatpak-chromium` at commit `ea602f733` (its Imgur
sources checked by SHA-256 against the tree that was built). It was built in aurora's `putgd-build` toolbox and run on
the host. Versions: Chromium 158.0.8127.107, Chrome 158.0.8127.107, Brave 1.100.62, Edge 158.0.4370.61 and
Vivaldi 8.3.4191.52, plus native Vivaldi 8.3.4191.52 from Vivaldi's official .deb, unpacked privately.

## 1. Feasibility probes ([probes/](probes/))

| Question | Result |
| --- | --- |
| Do fds 3/4 survive `flatpak run`, the app's wrapper and Chromium's sandbox? | Yes, for all five. `flatpak run --user <id> --remote-debugging-pipe` answers `Browser.getVersion` in 0.5 s. No port is opened ([cdppipe.py](probes/cdppipe.py)). |
| Where can the profile and the image go? | `~/.var/app/<id>/putgd/` (0700), the app's own folder. Every Flatpak has it, including Brave and Vivaldi, which have no `home` access. `DOM.setFileInputFiles` with a file there: the page reads all 12345 bytes. A file in /var/tmp gives an empty file list ([setfile.py](probes/setfile.py)). |
| Browser.close | The main process exits 0.10–0.55 s later. Over 10 runs, nothing was left and `flatpak ps` was empty. |
| SIGKILL of the whole group | Chromium and Vivaldi leave one idle portal-spawned `bwrap … --type=zygote` (about 2.4 MB, parent flatpak-portal) for good. SIGTERM first, then SIGKILL, leaves nothing, 4/4 ([hardkill.py](probes/hardkill.py)). |
| The pipe closing without Browser.close | Chromium and Chrome exit 0.10–0.15 s later and leave nothing ([pipeeof.py](probes/pipeeof.py)). |
| Vivaldi | A tab opened over CDP answers no `Page.enable`/`Runtime.enable` (still nothing after 150 s) until `Page.navigate`. Native Vivaldi on d69 (Debian 13) does the same. Navigating to about:blank first: 2.5 s, and the page hook runs. Chromium is unchanged, because it has a first page of its own ([beginorder.py](probes/beginorder.py)). |

## 2. put.gd worker, real anonymous uploads

[Driver](flatpak_chromium_run.py), from #2435's Firefox driver. Each upload's receipt was kept in a 0600 file until its
deletion was confirmed, then removed. Delete keys are `[redacted]` in every trace.

| Browser | Trace | Upload | Fetch | Delete | Link after | Album |
| --- | --- | --- | --- | --- | --- | --- |
| Chromium (Flatpak), plus `detectBrowsers` and `testUpload` | [trace](live-org.chromium.Chromium.jsonl) | `MR1Wdpb.png` | 200 `image/png` | done, album deleted | 302 → removed.png | `yvwIUwO` 404 |
| Chrome (Flatpak) | [trace](live-com.google.Chrome.jsonl) | `gkZY2ow.png` | 200 `image/png` | done, album deleted | 302 → removed.png | `HbMyUZW` 404 |
| Brave (Flatpak) | [trace](live-com.brave.Browser.jsonl) | `fhBRFGV.png` | 200 `image/png` | done, album deleted | 302 → removed.png | `79HVvFW` 404 |
| Edge (Flatpak) | [trace](live-com.microsoft.Edge.jsonl) | `WkQdsL7.png` | 200 `image/png` | done, album deleted | 302 → removed.png | `adTOiK0` 404 |
| Vivaldi (Flatpak) | [trace](live-com.vivaldi.Vivaldi.jsonl) | `L5CMBdL.png` | 200 `image/png` | done, album deleted | 302 → removed.png | `cgrEt13` 404 |
| Vivaldi (native .deb) | [trace](live-native-vivaldi.jsonl) | `arzlVjS.png` | 200 `image/png` | done, album deleted | 302 → removed.png | `sy3biNO` 404 |
| Vivaldi (native), **nightly worker before this change** | [trace](live-native-vivaldi-before.jsonl) | fails after 15 s: `imgur_browser_profile_busy` | | | | |

Each run took 8–12 s. `detectBrowsers` lists each Flatpak by its exported launcher (`…/exports/bin/<id>`), Firefox's
included, which is the #2471 fix. Every browser was chosen by that launcher as its program.

## 3. A killed worker ([killworker.py](killworker.py))

The worker was SIGKILLed while a Flatpak browser waited on a loopback page that never answers, so nothing reached Imgur.
Chromium (15 processes and 2 portal zygotes before), Vivaldi and Chrome all left 0 browser processes and 0 portal zygotes,
measured 1, 3 and 6 s later. The killed run's own folder stays behind, as a killed worker's run folder in /tmp
already did for native browsers.

## 4. Visible sign-in window ([visible_signin.py](visible_signin.py))

`signIn` with the Flatpak Chromium on the Plasma desktop opened imgur.com/signin in a visible window, not headless, with
the destination's profile at `~/.var/app/org.chromium.Chromium/putgd/imgur/imgur-flatpak-visible` (0700). The request was
then cancelled: the answer was `cancelled`, 0 processes were left, and `signOut` answered `profileRemoved: true` and
deleted the folder.

![Flatpak Chromium's visible Imgur sign-in window on aurora's Plasma desktop](visible-signin-flatpak-chromium.png)

Afterwards every `~/.var/app/<id>/putgd/` was empty except Chromium's empty `imgur/` folder, which sign-out leaves.
No worker, browser or portal zygote process was left, and the experiment profiles were deleted.

## 5. After Sol review: head `017a59ed2` (23:05–23:20 UTC)

Sol's review moved the guardian ahead of the browser. The guardian is now forked first, as the leader of its own
process group, and the browser joins that group, so the group's number can't be reused while a dead worker's guardian
still signals it. Built from `017a59ed2` (all six changed files checked by SHA-256 against the tree that was built):

- `imgur_rules` and `imgur_integration` pass, including the new `aDeadWorkersBrowserIsEnded`: a hung browser started
  through a fake `flatpak run` is ended by the guardian's SIGTERM after its worker is SIGKILLed.
- Killed worker, live (killworker.py): Flatpak Chromium and Chrome left 0 browser processes and 0 portal zygotes, both
  at this head and at `1321851e6`.
- A real anonymous upload through Flatpak Chromium: `6GiWo6s.png`, fetched (200 `image/png`), deleted, then
  302 → removed.png ([trace](live-head-017a59ed2-org.chromium.Chromium.jsonl)).

## 6. Pictures: Destinations → Imgur → Upload with (head `017a59ed2`)

A private resident of this build ran on aurora's Plasma 6.8 Wayland desktop under the desktop lock, with its own XDG
folders and runtime directory ([shot_setup.py](pictures/shot_setup.py)). `FLATPAK_USER_DIR` pointed at the real user
installation, which a private `XDG_DATA_HOME` would otherwise hide. The window reads `0.0.0-dev.unknown` because the
tree was synced without `.git`; it is commit `017a59ed2`. The resident added an Imgur destination and ran Check browser,
which found all six Flatpaks. Wayland opens a dropdown only for real input, so a temporary uinput absolute pointer
clicked it ([shot_click.py](pictures/shot_click.py)); an accessibility ShowMenu action reports success but opens nothing
([shot_open.py](pictures/shot_open.py)). Spectacle captured the screen, and the pictures were cropped to the window and
annotated with put.gd's own editor (`editor.open`/`apply`/`saveCopy`, [annotate.py](pictures/annotate.py)).

![Upload with lists the browsers installed from Flathub](pictures/upload-with-flatpak-browsers.png)

Choosing Chromium saved `browser: chromium`, `browserPath: /home/patrick/.local/share/flatpak/exports/bin/org.chromium.Chromium`
(`ui.imgurDestination inspect`), the Flatpak's exported launcher, which `choose()` turns back into `flatpak run` (#2471):

![Chromium from Flathub saved as its exported launcher](pictures/flatpak-chromium-saved-as-launcher.png)

Unannotated crops: [plain dropdown](pictures/upload-with-flatpak-browsers-plain.png),
[plain chosen](pictures/flatpak-chromium-saved-as-launcher-plain.png). Afterwards the private resident quit, its run
and runtime folders were deleted, no put.gd, worker or Flatpak process was left, and the lock was released clean.
