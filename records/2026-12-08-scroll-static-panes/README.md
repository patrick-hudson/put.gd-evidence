# Scrolling capture: static side panes before and after PR 2393

Physical desktop comparison, 2026-12-08. The reported fault was that fixed side panes could acquire streaks, ghost bands, and displaced foot content while the scroll capture stitched the moving middle column. This record tests the production packaged scrolling-capture path with actual browser pixels on the physical Aurora Fedora 45 test desktop, not offscreen replays.

**Result at the final tested head:** both synthetic captures improve; Zulip improves most ghost streaking versus nightly but the final head introduces a displaced `commits` row at the bottom (the intermediate head did not); MDN's selection ghosts persist. This is mixed visual evidence, not an unconditional acceptance.

## Environment and exact binaries

- Aurora Fedora 45 (testing-45.20261101.2), Plasma and KWin 6.8.2, native Wayland, 1920 × 1080 desktop.
- Mozilla Firefox 161.0.1, native Wayland (Flatpak browser), isolated test profile, 100% zoom. Both put.gd binaries are AppImages. Each resident ran separately with private XDG config, data, cache, state, and runtime folders; no destinations or credentials were configured, and the output was a local PNG only.
- **BEFORE:** published nightly `26.1208.8157-nightly`, commit `597cde2597912daf2efaf04ffa93e30661c77a99`, AppImage SHA-256 `a109f355df12c725af97a9e06476ed57ba8c04be7f7e94004eec78f543804c7c`.
- **AFTER (final head requested for this test):** `26.1208.8172-dev+gfdcb0a55b1ee`, commit `fdcb0a55b1ee9c01ff75bb4e6ed3afb70c9bbfd2`; [CI run 48027446594](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48027446594), `packages / appimage` passed. AppImage SHA-256 `d9e078b3bfe38841d5977f5cf005a6ea0df184ca849a7f2623282c9439fa4671`.
- Intermediate `26.1208.8169-dev+gb9fca576ca61`, commit `b9fca576ca615dd4c0640f2f9b0e8a59695cadea`, [CI run 48022033299](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48022033299); AppImage SHA-256 `f38ebbd630a5fd2c4bfc30bbd33de7c700b4fa9b993f3c21b9f13519c27df395`.
- Initial rehearsal `26.1208.8166-dev+gfbb84443f4b2`, commit `fbb84443f4b26d2b50a934b85384c56cb9f1de51`, [CI run 48005809479](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48005809479) (binary-build job passed; source-download job failed with HTTP 503); AppImage SHA-256 `a14c767081ededba37257afd0704c0bba93c943760c1d140d9d82c742a470e08`.
- Version/commit identity read from each running package's `--version-json` and recorded in the matching identity JSON.

## Pages and matched geometry

Coordinates are logical pixels `[x,y,width,height]`. The same rectangle and wheel position were used for all builds of each page; initial state was inspected in Firefox before each capture.

| Page | URL and starting state | Browser geometry | Capture rectangle | Pointer |
|---|---|---|---|---|
| Synthetic | [three-pane-chat.html](three-pane-chat.html), local file; default 220 numbered invented messages, #1 visible. Fixed dark side panes and account footer, independent middle scroll element | 160,26,1600,982 | 160,111,1600,897 | 960,550 |
| Synthetic-wide | Same file and initial state, capture 4 px past right and 6 px past bottom of browser window to include wallpaper strip | 160,26,1600,982 | 160,111,1604,903 | 960,550 |
| Zulip | [Public dark spectator view](https://chat.zulip.org/#narrow/channel/2-general/topic//near/2285804), #general > general chat, anchored near message 2285804 (Oct 27 2025). Same left list entries verified, ending automated testing, backend, commits. Public channel icon colours changed live. | 160,26,1600,982 | 160,111,1600,897 | 1200,550 |
| MDN | [JavaScript Array reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array), document top and dark theme, left reference navigation and right In this article list. Ads changed between nightly and later captures; intermediate and final retakes used the same open page. | 200,48,1600,982 | 200,133,1600,897 | 1000,590 |

Zulip does not show the member list to a logged-out spectator, so its right pane is blank; MDN was added to cover a public dark three-column document with two functional sidebars. No login on either site. The selected Zulip anchor starts the chosen historical slice, not the first-ever message in the channel.

## Input and reproducibility

Production `putgd-cli scroll.capabilities` indicated native KWin capture and fake-input availability. The initial nightly auto-scroll probe failed on the synthetic inner scroll element, while wheel input through the physical VNC session worked. Therefore all eight main comparison captures and the earlier retained rounds use the same manual-input path: `scroll.prepare` with explicit rectangle, `driver: user` and `maxHeight: 12000`; `scroll.start`; wait for first frame; execute the fixed [wheel list](wheel-events.txt) using [browser-control.py](browser-control.py) against the test browser only. It sends 600 wheel-down notches (570 at 0.18 s and 30 at 0.60 s, each press held 0.02 s), with a 0.25 s initial pointer settle. Wait one second, then `scroll.stop` if still capturing and `scroll.inspect`. Cap results explicitly mean partial images, not end-of-content proof. `done` denotes a capture finished by the driver; it is the observed historical slice, not an automatic end-of-content claim. Cursor is not visible in the composed images.

[driver.py](driver.py) launches the private resident and performs these session calls. [position-browser.py](position-browser.py) is the one-shot, active test Firefox-only geometry adjustment used to reproduce the exact MDN window position (unloaded afterwards). [run-manifest.json](run-manifest.json) records precise inputs plus capture SHA-256 values. Original outputs are under `raw/`; earlier rounds and diagnostic attempts are under `prior/`. [compare-final.py](compare-final.py) generates the two-column comparisons and [annotation-notes.json](annotation-notes.json) supplies the reviewed boxes and labels. Full images scaled to 49.75% for synthetic, synthetic-wide and MDN; 61.865% for Zulip. All crop halves retain 1× pixels (only annotation borders and caption strips added). Earlier and final AFTER pane comparisons use their own equal-scale 1× crops. No raw capture is larger than 50 MiB.

## Main comparison captures

| Capture | End reason | Height (px) | Frames placed | Frames skipped | Ended lost | Bytes |
|---|---|---:|---:|---:|---|---:|
| [before-synthetic](raw/before-synthetic.png) | height_cap | 12,000 | 963 | 0 | false | 2,105,565 |
| [after-synthetic](raw/after-synthetic.png) | height_cap | 12,000 | 948 | 0 | false | 2,099,114 |
| [before-synthetic-wide](raw/before-synthetic-wide.png) | height_cap | 12,000 | 907 | 0 | false | 2,134,398 |
| [after-synthetic-wide](raw/after-synthetic-wide.png) | height_cap | 12,000 | 961 | 0 | false | 2,108,005 |
| [before-zulip](raw/before-zulip.png) | done | 9,650 | 761 | 0 | false | 1,937,891 |
| [after-zulip](raw/after-zulip.png) | done | 9,649 | 756 | 0 | false | 1,918,292 |
| [before-mdn](raw/before-mdn.png) | height_cap | 12,000 | 954 | 0 | false | 2,071,432 |
| [after-mdn](raw/after-mdn.png) | height_cap | 12,000 | 957 | 0 | false | 2,062,455 |

All eight main captures placed their frames without skips or track loss. SHA-256 of every retained raw PNG matches its inspect result.

## What the pictures show

- **Synthetic: better.** The nightly image has a dark vertical band across the left pane and residual red bands under the coloured Ops box in the right pane. Both disappear in the final head; the account widget is at the bottom, and the fixed pane fills are uniform. Nothing worse observed. [Full comparison](synthetic-full.png), [left middle](synthetic-left-middle.png), [right first](synthetic-right-first.png).
- **Synthetic-wide: better.** A repeated desktop wallpaper strip down the right and uneven left-pane seam disappear from the composed middle. The strip retained on the initial and final actual screen edges is the deliberately captured desktop. Account widget at foot. Nothing worse observed. [Full comparison](synthetic-wide-full.png), [right middle](synthetic-wide-right-middle.png), [right last](synthetic-wide-right-last.png).
- **Zulip: mixed.** Nightly shows broad horizontal grey ghost lines in the left middle and last screen. Final head reduces them to much narrower marks, but the `commits` channel is missing from the first screen and stranded at the bottom. `automated testing` and `backend` remain at the top. The blank spectator pane retains outer-edge marks. The displaced entry is worse than nightly. [Full comparison](zulip-full.png), [left first](zulip-left-first.png), [left middle](zulip-left-middle.png), [left last](zulip-left-last.png).
- **MDN: substantially unchanged.** The repeated blue selected-row streaks in the left and dark blue bands in the right still occur. Ads changed independently of the binary. Bottom fragments vary a little; no demonstrated meaningful improvement. [Full comparison](mdn-full.png), [left middle](mdn-left-middle.png), [right last](mdn-right-last.png).

Compared with the rehearsal `fbb84443f`, the final head still retains clean synthetic panes and the same MDN fault. In Zulip two of the rehearsal's three bottom channels are restored to the top; one remains stranded at the foot. Compared with the intervening `b9fca576c` AFTER set, the final head regresses on Zulip: all three entries were correctly at the top and the foot and middle were smooth in the intermediate run, whereas final moves `commits` to the foot and restores narrow streaks. The same starting left entries were confirmed in both cases; live icon colours differed. This is an observed capture difference, not proof of its exact cause. [Intermediate vs final first](prior/intermediate-vs-final/zulip-left-first.png), [middle](prior/intermediate-vs-final/zulip-left-middle.png), [last](prior/intermediate-vs-final/zulip-left-last.png). Synthetic and synthetic-wide pane crops remain visually clean in both later sets, and MDN's characteristic streaks persist.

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

The first four nightly synthetic auto-scroll attempts (three native Wayland browser rounds and a separate XWayland browser attempt) did not scroll; the fifth recheck after resetting the keyboard modifiers also failed. Each inspected one 897-row frame, 8 steps, 0 pixels per notch, `pausedBy: no_movement` while active, and `scrolledBy: none` at stop. The final stop was `done`, not end-of-content. The page scrolls in an inner element, not the document. Manual VNC wheel input moved it normally. Auto-scroll on MDN's ordinary document worked: 12,000 rows, 34 placed, 33 steps, 171 px/notch, no skips/loss. This distinction was why the campaign used the fixed manual driver. The first rehearsal-wide manual run was interrupted externally; the partial image and its inspect receipt are retained, and the full repeat is used for comparison.

Physical desktop leases were acquired and cleanly released for the rehearsal on 07:12:30–07:17:48 and 07:20:35–07:52:52 UTC. The later retake used the same desktop 09:10:13–09:47:24 UTC, also cleanly released. No project code, test, documentation, installed package, or PR was changed by this lab run.
