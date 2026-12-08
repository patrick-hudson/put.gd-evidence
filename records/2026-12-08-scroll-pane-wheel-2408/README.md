# Scrolling capture: auto-scroll moves a chat pane whose first wheel point is over a fixed pane (#2408, PR #2411)

Physical desktop check, 2026-12-08, on k72 under its desktop lock.

**Result:** with the published nightly, auto-scroll on the synthetic three-pane chat page sends 8 wheel steps and the message pane never moves (one frame). With the PR's build, the same page scrolls to the 12,000-row cap. MDN, a page where the whole document scrolls, still reaches the cap with the PR's build.

![Before and after](overview-annotated.png)

## Environment and builds

- k72: Kubuntu 26.04, Plasma and KWin 6.6.6, native Wayland, 1920 × 1080. Firefox 161.0 (snap), fresh test profile each launch, `general.smoothScroll` off, kiosk mode. The frames come from the KWin screencast, and the pointer and wheel go through KWin fake input.
- **Before:** the installed package `putgd 26.1207.8148~nightly`, commit `6a7f4cff1da51f6c3b852ec8ed0d636241c766fe` ([identity](raw/nb-identity.json)).
- **After:** the AppImage from [CI run 48047985719](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/48047985719) on `candidate/pane-wheel-2408`, `26.1208.8214-dev+g86508e831f76`, commit `86508e831f76de502e5b1349c33c5aabf0541d51` (the PR head) ([identity](raw/ca-identity.json)). AppImage SHA-256 `d2069e11525272cbcd3aa94498aae51dae6e13307d4ef6283f98d8bf09d5ff80`.
- Each build ran as a private resident with its own XDG folders and runtime directory, saving locally only, with scrolling from the top off.

## Page and region

The test page is [three-pane-1008.html](tools/three-pane-1008.html). It is the page from `records/2026-12-08-scroll-static-panes` with `html, body { height: 1008px }` added, so that in a full-screen kiosk window its input bar sits at the foot of the issue's region, as it did on aurora. The region is `160,111 1600×897`, and put.gd's bar sits below it, so the pointer rests beneath the region between wheel steps. The first wheel point (48 px inside the lower edge, level with the rest) falls on the fixed left pane.

## Captures

| Capture | Build | End | Rows | Frames placed | Steps | px per notch | Scrolled by |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| [Chat, before](raw/nb-chat.png) | nightly 8148 | done | 897 | 1 | 8 | 0 | none |
| [Chat, after](raw/ca-chat.png) | PR 86508e831 | height_cap | 12,000 | 62 | 64 | 180 | put.gd |
| [MDN Array reference, after](raw/ca-mdn.png) | PR 86508e831 | height_cap | 12,000 | 54 | 54 | 207 | put.gd |

The before run paused with `no_movement` after two steps at each of the four wheel points, both centre points over the message pane included. Every PNG's SHA-256 matches its inspect result ([before](raw/nb-chat-inspect.json), [after](raw/ca-chat-inspect.json), [MDN](raw/ca-mdn-inspect.json)). In the after image the messages run on in order (#1 onward) with the side panes kept still.

## Cause, as measured

A small KWin fake-input client ([fakeprobe.c](tools/fakeprobe.c), driven by [fx.py](tools/fx.py)) turned the wheel on the same page with the published nightly's capture running (`driver: user`, so put.gd's bar was up and the pointer rested on it between steps). Two steps went over the left pane, then three at the centre of the message pane:

| Sequence | Centre steps |
| --- | --- |
| As put.gd sends it: pointer to the point, again to the same point, wheel | still, in two runs out of two |
| First to 2 px beside the point, then onto it, wheel | moved |
| As put.gd sends it, but 2 s between steps | moved |

With no capture running the pointer's rest was inside the full-screen Firefox window, and every order moved the pane. The same was true of VNC wheel clicks ([vx.py](tools/vx.py)). Firefox keeps the wheel events of a run on the element its first event reached until the pointer moves within the window or the wheel rests for about 1.5 s. A pointer that leaves for put.gd's bar and comes back is not a motion within the window, and a second move to the same place is no event on KWin. So the first step's element (the left pane) took every later step. The PR enters 2 px beside the wheel point, then moves onto it.

## Reproduce

[d.py](tools/d.py) starts the private residents, the browser and the captures; [proof.sh](tools/proof.sh) is the run. The overview was annotated with put.gd's own editor in a headless private resident ([annotate.py](tools/annotate.py), [shapes](tools/annotations.json)); [overview-raw.png](overview-raw.png) is the picture before annotation. The two right-hand columns are the full captures scaled to a quarter.
