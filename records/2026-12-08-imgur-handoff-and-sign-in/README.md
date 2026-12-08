# Imgur browser handoff and sign-in on native Kubuntu

8 December 2026, 13:20–13:23 UTC (07:20–07:23 CST). PR #2417 worker source
`c322b531dc555417ebb1363ebb7c07d5310377e5`, built by the Imgur lead on k72 with
the dev preset in `~/work/imgur4/src` (build and ctest logs both EXIT=0).
Worker binary SHA-256:
`72cd17194af4469f108c150a927d4a025c692c893cd67e87bed3360b7c685cd4`.
The rsync build's embedded version provenance is unknown; the lead confirmed
the source head and binary. No other build or install was performed by this test.

Native **k72**, Kubuntu 26.04, KDE Plasma/KWin 6.6.6, Wayland;
desktop lock `imgur-proof-1208`, acquired 13:20:49 UTC. Firefox Snap 161.0-1
(revision 9269) was the only supported browser installed. Automatic Firefox
selection with no browserPath override found `/snap/bin/firefox` and
`snap:firefox` (see [detect.jsonl](detect.jsonl)). Chromium was absent on k72;
d69 had both browsers but was held by the nightly and shared quiet lease.
Aurora had no supported native browser on PATH.

## Results

| Check | Outcome |
|---|---|
| Forced handoff, anonymous Firefox Snap testUpload | PASS: headless → visible on same throwaway run, banner, upload completed automatically, verified PNG, image and album deleted, browser/run gone |
| Forced handoff, anonymous Firefox Snap 48×48 upload | PASS: same run/profile handoff, visible banner, PNG 200, remove checkpoint done with albumDeleted true, browser/run gone |
| Close while actual challenge waits | NOT RUN: real page proceeded immediately; closing after file handover risks an orphan. Fixture challengeclosed covers this distinction separately. |
| Chromium live handoff | NOT RUN: Chromium not installed on k72 |
| Worker signIn window, close without signing in | PASS: real blank Imgur login form; clicked browser window X; exact reply `{"ok":true,"result":{"signedIn":false}}` |
| Lab-account sign-in and signed-in headless upload | BLOCKED: lab driver stopped before typing when a CAPTCHA/challenge iframe was present; no credentials submitted, no cookie observed, no signed upload attempted |
| signOut both new profiles | PASS: both replies `{"ok":true,"result":{"profileRemoved":true,"signedIn":false}}`, both folders absent |
| Cleanup | PASS: both uploaded links answered 302 to removed.png; no new browser processes, no throwaway run folders, desktop lease released after clean check |

## Forced handoff (lab switch, not a real Imgur challenge)

The worker was invoked with `PUTGD_IMGUR_FORCE_CHALLENGE=1` for the two anonymous
requests. This switch stops the headless send before the file is handed to the
page. In each run the headless Firefox main process exited; a visible Firefox
main process appeared with **the same** run folder in the Snap common directory.
The visible browser displayed put.gd's dark banner: “put.gd: Imgur wants to check
that a person is uploading. Complete the check here. put.gd then finishes the
upload and closes this window.” The real page did not ask for any interactive
check; upload continued without input. The window closed automatically.

* [Test upload banner](test-firefox-frame-012.png), [real Upload Complete](test-firefox-frame-018.png),
  [desktop after close](test-firefox-after.png), [worker and process trace](test-firefox.jsonl).
* [48×48 upload banner](upload-firefox-frame-013.png), [real Upload Complete](upload-firefox-frame-019.png),
  [desktop after close](upload-firefox-after.png), [worker and process trace](upload-firefox.jsonl).

Synthetic images only; every upload and its album were deleted:

| Direct image link (now removed) | Album | Result |
|---|---|---|
| https://i.imgur.com/WEX0EkV.png | qnLMAeQ | testUpload: uploaded, linkStatus 200, linkIsImage true, imageDeleted true, albumDeleted true, linkAfterDelete missing. Independent curl 302 → https://i.imgur.com/removed.png |
| https://i.imgur.com/lUAxLFn.png | H3ngg6U | upload receipt account anonymous; independent curl 200 PNG; remove status removed, progress phase done, albumDeleted true; curl 302 → https://i.imgur.com/removed.png |

The initial independent Python urllib HEAD to the first image returned 429;
the requested ordinary curl HEAD returned 302 to removed.png shortly afterward.
Both links were rechecked with curl at clean-up (13:23:14 UTC).

## Sign-in

The worker opened a visible Firefox Snap window from its own fresh profile
`live-k72-signin-window`. [Blank sign-in screen](signin-window-frame-031.png)
shows normal Imgur username/password and provider controls, with a reCAPTCHA
badge in the bottom right. No fields were filled. Closing the window with its
X returned signedIn false. [After close](signin-window-after.png),
[worker trace](signin-window.jsonl).

The laboratory BiDi driver then opened a visible Firefox on the distinct
destination profile `live-k72-signed`, using the actual Snap profile path
under `~/snap/firefox/common/putgd/imgur/`. It was intended to stand in for the
person's typing, not solve or evade any checks. The driver detected a CAPTCHA
or challenge iframe before typing and stopped, per the stop-at-check rule.
The page text did not include an explicit challenge or error message; this is
a conservative stop on iframe presence (possibly the standard reCAPTCHA badge),
not evidence that the lab account was rejected. Exact non-secret page text and
the driver result are in [signed-driver.jsonl](signed-driver.jsonl). No
credential values were sent to the page; no screenshot was captured during the
credential-handling driver. Its output was guarded in-process against either
credential value. The subsequent signed upload proof remains unestablished.

Worker signOut removed both test profiles:
[sign-out trace](signin-clean.jsonl). No browser processes or temporary run
folders remained. The temporary directory was cleaned, both links were checked
again (see [final cleanup](final-cleanup.txt)), and the desktop lock's cleanup
check found nothing new. The verified release receipt is
`/home/patrick/putgd-lab/locks/history/2026-12-08T13-23-18Z-release.json`
on k72. No package or existing user objects were modified.

All displayed frames are full physical desktop captures via the existing VNC
wall tile. Raw delete keys and credential values were never printed or saved in
this record; the worker receipt used for remove was kept in the driver process.
