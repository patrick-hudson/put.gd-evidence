# Scrolling capture: static side panes before and after PR 2393

Physical desktop comparison, 2026-12-08. The reported fault was that fixed side panes could acquire streaks, ghost bands, and displaced foot content while the scroll capture stitched the moving middle column. This record tests the production packaged scrolling-capture path with actual browser pixels on the physical Aurora Fedora 45 test desktop, not offscreen replays.

**Result at the final tested head:** both synthetic captures improve; all five valid Zulip captures keep the left pane intact, including a run with a link status overlay in the first frame. MDN selection ghosts persist, and the static-column pass does not run on that page.

## Environment and exact binaries

- Aurora Fedora 45 (testing-45.20261101.2), Plasma and KWin 6.8.2, native Wayland, 1920 × 1080 desktop.
- Mozilla Firefox 161.0.1, native Wayland (Flatpak browser), isolated test profile, 100% zoom. Both put.gd binaries are AppImages. Each resident ran separately with private XDG config, data, cache, state, and runtime folders; no destinations or credentials were configured, and the output was a local PNG only.
- **BEFORE:** published nightly `26.1208.8157-nightly`, commit `597cde2597912daf2efaf04ffa93e30661c77a99`, AppImage SHA-256 `a109f355df12c725af97a9e06476ed57ba8c04be7f7e94004eec78f543804c7c`.
- **AFTER (final head):** `26.1208.8186-dev+g9e73912b0247`, commit `9e73912b02475ac4ceed512aab01527db60c132c`; [CI run 48070198319](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48070198319), `packages / appimage` passed. AppImage SHA-256 `fe02dfe3849bbbfc2abbb6bea34b3750298b42899fb11506a8a9aabe7c127fd2`.
- Prior AFTER (superseded): `26.1208.8172-dev+gfdcb0a55b1ee`, commit `fdcb0a55b1ee9c01ff75bb4e6ed3afb70c9bbfd2`; [CI run 48027446594](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48027446594), `packages / appimage` passed. AppImage SHA-256 `d9e078b3bfe38841d5977f5cf005a6ea0df184ca849a7f2623282c9439fa4671`.
- Intermediate `26.1208.8169-dev+gb9fca576ca61`, commit `b9fca576ca615dd4c0640f2f9b0e8a59695cadea`, [CI run 48022033299](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48022033299); AppImage SHA-256 `f38ebbd630a5fd2c4bfc30bbd33de7c700b4fa9b993f3c21b9f13519c27df395`.
- Initial rehearsal `26.1208.8166-dev+gfbb84443f4b2`, commit `fbb84443f4b26d2b50a934b85384c56cb9f1de51`, [CI run 48005809479](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48005809479) (binary-build job passed; source-download job failed with HTTP 503); AppImage SHA-256 `a14c767081ededba37257afd0704c0bba93c943760c1d140d9d82c742a470e08`.
- Version/commit identity read from each running package's `--version-json` and recorded in the matching identity JSON.

## Pages and matched geometry

Coordinates are logical pixels `[x,y,width,height]`. The same rectangle and original wheel position were used in the main pair for each page; Zulip additionally used the link-column and initial-link pointer positions below; initial state was inspected in Firefox before each capture.

| Page | URL and starting state | Browser geometry | Capture rectangle | Pointer |
|---|---|---|---|---|
| Synthetic | [three-pane-chat.html](three-pane-chat.html), local file; default 220 numbered invented messages, #1 visible. Fixed dark side panes and account footer, independent middle scroll element | 160,26,1600,982 | 160,111,1600,897 | 960,550 |
| Synthetic-wide | Same file and initial state, capture 4 px past right and 6 px past bottom of browser window to include wallpaper strip | 160,26,1600,982 | 160,111,1604,903 | 960,550 |
| Zulip | [Public dark spectator view](https://chat.zulip.org/#narrow/channel/2-general/topic//near/2285804), #general > general chat, anchored near message 2285804 (Oct 27 2025). Same left list entries verified, ending automated testing, backend, commits. Public channel icon colours changed live. | 160,26,1600,982 | 160,111,1600,897 | 1200,550 (a/e); 600,550 (b/d); 600,287 (c) |
| MDN | [JavaScript Array reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array), document top and dark theme, left reference navigation and right In this article list. Ads changed between nightly and the final retake; all captures start at document top. | 200,48,1600,982 | 200,133,1600,897 | 1000,590 |

Zulip does not show the member list to a logged-out spectator, so its right pane is blank; MDN was added to cover a public dark three-column document with two functional sidebars. No login on either site. The selected Zulip anchor starts the chosen historical slice, not the first-ever message in the channel.

## Input and reproducibility

Production `putgd-cli scroll.capabilities` indicated native KWin capture and fake-input availability. The initial nightly auto-scroll probe failed on the synthetic inner scroll element, while wheel input through the physical VNC session worked. Therefore all main comparison captures and the earlier retained rounds use the same manual-input path: `scroll.prepare` with explicit rectangle, `driver: user` and `maxHeight: 12000`; `scroll.start`; wait for first frame; execute the fixed [wheel list](wheel-events.txt) using [browser-control.py](browser-control.py) against the test browser only. It sends 600 wheel-down notches (570 at 0.18 s and 30 at 0.60 s, each press held 0.02 s), with a 0.25 s initial pointer settle. Wait one second, then `scroll.stop` if still capturing and `scroll.inspect`. Cap results explicitly mean partial images, not end-of-content proof. `done` denotes a capture finished by the driver; it is the observed historical slice, not an automatic end-of-content claim. Cursor is not visible in the composed images.

[driver.py](driver.py) launches the private resident and performs these session calls. [position-browser.py](position-browser.py) is the one-shot, active test Firefox-only geometry adjustment used to reproduce the exact MDN window position (unloaded afterwards). [run-manifest.json](run-manifest.json) records precise inputs plus capture SHA-256 values. Original outputs are under `raw/`; earlier rounds and diagnostic attempts are under `prior/`. [compare-final.py](compare-final.py) generates the two-column comparisons and [annotation-notes.json](annotation-notes.json) supplies the reviewed boxes and labels. Full images scaled to 49.75% for synthetic, synthetic-wide and MDN; 61.865% for Zulip. All crop halves retain 1× pixels (only annotation borders and caption strips added). The earlier intermediate-vs-fdcb0a55b pane comparisons are retained under prior/. No raw capture is larger than 50 MiB.

## Main comparison captures

| Capture | End reason | Height (px) | Frames placed | Frames skipped | Ended lost | Bytes |
|---|---|---:|---:|---:|---|---:|
| [before-synthetic](raw/before-synthetic.png) | height_cap | 12,000 | 963 | 0 | false | 2,105,565 |
| [after-synthetic](raw/after-synthetic.png) | height_cap | 12,000 | 955 | 0 | false | 2,097,795 |
| [before-synthetic-wide](raw/before-synthetic-wide.png) | height_cap | 12,000 | 907 | 0 | false | 2,134,398 |
| [after-synthetic-wide](raw/after-synthetic-wide.png) | height_cap | 12,000 | 962 | 0 | false | 2,108,701 |
| [before-zulip](raw/before-zulip.png) | done | 9,650 | 761 | 0 | false | 1,937,891 |
| [after-zulip-original-pointer](raw/after-zulip-original-pointer.png) | done | 9,649 | 753 | 0 | false | 1,845,924 |
| [after-zulip-hover-while-scrolling](raw/after-zulip-hover-while-scrolling.png) | done | 9,649 | 754 | 0 | false | 1,848,349 |
| [after-zulip-started-on-link](raw/after-zulip-started-on-link.png) | done | 9,649 | 759 | 0 | false | 1,861,537 |
| [after-zulip-hover-while-scrolling-repeat](raw/after-zulip-hover-while-scrolling-repeat.png) | done | 9,649 | 755 | 0 | false | 1,851,814 |
| [after-zulip-original-pointer-repeat](raw/after-zulip-original-pointer-repeat.png) | done | 9,649 | 762 | 0 | false | 1,849,728 |
| [before-mdn](raw/before-mdn.png) | height_cap | 12,000 | 954 | 0 | false | 2,071,432 |
| [after-mdn](raw/after-mdn.png) | height_cap | 12,000 | 966 | 0 | false | 2,041,668 |

All 12 main captures placed frames without skips or track loss. The eight final-head captures include five valid Zulip full-list runs, all five passing both pane checks. Two extra Zulip attempts are retained below (one external interruption that nevertheless captured the full slice and passed the pane checks, and one non-scrolling input attempt). SHA-256 of all raw PNGs was verified against inspect.

## What the pictures show

- **Synthetic: better.** The nightly image has a dark vertical band across the left pane and residual red bands under the coloured Ops box in the right pane. Both disappear in the final head; the account widget is at the bottom, and the fixed pane fills are uniform. Nothing worse observed. [Full comparison](synthetic-full.png), [left middle](synthetic-left-middle.png), [right first](synthetic-right-first.png).
- **Synthetic-wide: better.** A repeated desktop wallpaper strip down the right and uneven left-pane seam disappear from the composed middle. The strip retained on the initial and final actual screen edges is the deliberately captured desktop. Account widget at foot. Nothing worse observed. [Full comparison](synthetic-wide-full.png), [right middle](synthetic-wide-right-middle.png), [right last](synthetic-wide-right-last.png).
- **Zulip: better.** Nightly has broad grey ghost bands in the left pane. All five full-list captures of the exact final head retain the channel list in the first screen, with a uniform left interior and no displaced list fragments at the foot. The blank right spectator pane remains blank with similar outer-edge marks. In (c), the browser status line is already over the bottom of the first screen; the captured overlay obscures the lower part of the commits entry exactly as the browser did. No entry is moved to the bottom. [Full (a)](zulip-full.png), [left first](zulip-left-first.png), [left middle](zulip-left-middle.png), [left last](zulip-left-last.png), [hover last (b)](zulip-b-left-last.png), [started on link first (c)](zulip-c-left-first.png), [started on link last (c)](zulip-c-left-last.png).
- **MDN: substantially unchanged.** The static-column pass does not run on this page (observed in prior private diagnostic traces: all columns left the pass at the first pair). Blue selected-row streaks on the left persist. Right-side bands differ, including thin blue horizontal streaks in the final capture versus a dark blue vertical band in nightly; the live ad content differed. No demonstrated meaningful improvement, nor a demonstrated regression from the static-column pass. [Full](mdn-full.png), [left middle](mdn-left-middle.png), [right last](mdn-right-last.png).

In the superseded fdcb0a55b Zulip set, the browser's status line fading in tripped the arrival test and a list entry was taken as a pinned foot; one traced run in seven had a column inside the list taken as the moving page's, cutting the pane. The prior b9fca576c capture had all three bottom entries together at the top. A later head, despite review approval, lost a word on a recorded Hacker News page and cut one on Wikipedia; the parent found these by visual corpus comparison, bisected them to two rules, and fixed them. The raw fdcb0a55b set is retained under [prior/fdcb0a55b](prior/fdcb0a55b/), the b9fca576c images as prior/intermediate-*.png, and their original side-by-sides under [prior/intermediate-vs-final](prior/intermediate-vs-final/). None of the traced diagnostic package images or traces are included here. The parent reports that on the final head the 160-sequence recorded corpus placed frame-for-frame as nightly with no page text lost; 34 images differ, 13 better (all Stack Overflow), 21 edge pixels only, none worse. That is a separate recorded-corpus result, not this desktop run.

### Zulip pixel checks

The supplied [check script](zulip-check.py) lists nonuniform 8-pixel cells in x0..343 through the middle of the image; cells below 42 are the static interior. For each valid capture the first-screen left pane was also compared visually against its start witness: no cut list entries in any run. The final 60 rows x130..335 were uniformly RGB (28,28,28) in every capture. Ink is present at the first-screen foot and absent at the image foot. Cell 42 straddles the boundary.

| Run | Pointer | Undrawn cells | First-foot ink rows | Image-foot ink | Not-cut |
|---|---|---|---|---|---|
| (a) | 1200,550 | {42: (1,3220)} | 868–881 | none | pass |
| (b) | 600,550 | {42: (8,714)} | 868–881 | none | pass |
| (c) | 600,287 | {} | 868–896 (status overlay) | none | pass |
| (d) | 600,550 | {42: (8,713)} | 868–881 | none | pass |
| (e) | 1200,550 | {} | 868–881 | none | pass |

## Earlier captures and diagnostic attempts

| Capture | End reason | Height (px) | Frames placed | Frames skipped | Ended lost | Bytes |
|---|---|---:|---:|---:|---|---:|
| [before-mdn-auto-probe](prior/before-mdn-auto-probe.png) | height_cap | 12,000 | 34 | 0 | false | 1,953,407 |
| [before-synthetic-attempt1](prior/before-synthetic-attempt1.png) | done | 897 | 1 | 0 | false | 172,517 |
| [before-synthetic-attempt2](prior/before-synthetic-attempt2.png) | done | 897 | 1 | 0 | false | 172,517 |
| [before-synthetic-attempt3](prior/before-synthetic-attempt3.png) | done | 897 | 1 | 0 | false | 172,517 |
| [before-synthetic-auto-recheck](prior/before-synthetic-auto-recheck.png) | done | 897 | 1 | 0 | false | 172,516 |
| [before-synthetic-xwayland](prior/before-synthetic-xwayland.png) | done | 897 | 1 | 0 | false | 172,516 |
| [intermediate-mdn](prior/intermediate-mdn.png) | height_cap | 12,000 | 963 | 0 | false | 2,063,205 |
| [intermediate-synthetic](prior/intermediate-synthetic.png) | height_cap | 12,000 | 954 | 0 | false | 2,098,325 |
| [intermediate-synthetic-wide](prior/intermediate-synthetic-wide.png) | height_cap | 12,000 | 952 | 0 | false | 2,107,962 |
| [intermediate-zulip](prior/intermediate-zulip.png) | done | 9,649 | 758 | 0 | false | 1,844,696 |
| [rehearsal-mdn](prior/rehearsal-mdn.png) | height_cap | 12,000 | 954 | 0 | false | 2,072,696 |
| [rehearsal-synthetic](prior/rehearsal-synthetic.png) | height_cap | 12,000 | 953 | 0 | false | 2,099,112 |
| [rehearsal-synthetic-wide](prior/rehearsal-synthetic-wide.png) | height_cap | 12,000 | 957 | 0 | false | 2,107,720 |
| [rehearsal-synthetic-wide-interrupted](prior/rehearsal-synthetic-wide-interrupted.png) | done | 8,381 | 646 | 0 | false | 1,473,401 |
| [rehearsal-zulip](prior/rehearsal-zulip.png) | done | 9,649 | 754 | 0 | false | 1,922,410 |
| [after-mdn](prior/fdcb0a55b/after-mdn.png) | height_cap | 12,000 | 957 | 0 | false | 2,062,455 |
| [after-synthetic](prior/fdcb0a55b/after-synthetic.png) | height_cap | 12,000 | 948 | 0 | false | 2,099,114 |
| [after-synthetic-wide](prior/fdcb0a55b/after-synthetic-wide.png) | height_cap | 12,000 | 961 | 0 | false | 2,108,005 |
| [after-zulip](prior/fdcb0a55b/after-zulip.png) | done | 9,649 | 756 | 0 | false | 1,918,292 |
| [after-zulip-c-interrupted](prior/after-zulip-c-interrupted.png) | done | 9,649 | 759 | 0 | false | 1,855,790 |
| [after-zulip-c-no-movement](prior/after-zulip-c-no-movement.png) | done | 897 | 1 | 0 | false | 226,708 |

The first (c) wheel process was externally interrupted (exit 143) after obtaining all 9649 rows; the checker returned {42: (1,3676)}, first ink 868–896 and no image-foot ink, and the left pane and tail were intact. A following attempt placed only one frame (wheel input did not move the page); its image is too short for the check script. Resetting the pointer input and visually verifying wheel scrolling, then reopening the same anchor and confirming the starting link status overlay, resolved that input problem. The complete repeat is the main (c) capture.

The first four nightly synthetic auto-scroll attempts (three native Wayland browser rounds and a separate XWayland browser attempt) did not scroll; the fifth recheck after resetting the keyboard modifiers also failed. Each inspected one 897-row frame, 8 steps, 0 pixels per notch, `pausedBy: no_movement` while active, and `scrolledBy: none` at stop. The final stop was `done`, not end-of-content. The page scrolls in an inner element, not the document. Manual VNC wheel input moved it normally. Auto-scroll on MDN's ordinary document worked: 12,000 rows, 34 placed, 33 steps, 171 px/notch, no skips/loss. This distinction was why the campaign used the fixed manual driver. The first rehearsal-wide manual run was interrupted externally; the partial image and its inspect receipt are retained, and the full repeat is used for comparison.

Physical desktop leases were acquired and cleanly released for the rehearsal on 07:12:30–07:17:48 and 07:20:35–07:52:52 UTC. The superseded retake used the same desktop 09:10:13–09:47:24 UTC, also cleanly released. Final-head retake acquired both leases at 14:06:00 UTC. No project code, test, documentation, installed package, or PR was changed by this lab run.
