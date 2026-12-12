# Drawing on a recording in private review

[Issue #2537](https://github.com/patrick-hudson/put.gd-desktop/issues/2537) · [Code #2549](https://github.com/patrick-hudson/put.gd-desktop/pull/2549) · [Companion guide #2550](https://github.com/patrick-hudson/put.gd-desktop/pull/2550)

Captured on Linux Mint 22.3, Cinnamon 6.6.9, native X11 at 1920 × 1080. The before build used nightly source a8f33e75f6d607a8c13bc6a7827db25d8b4b3d0a. The after build used cbe1cd9183eb1aa17948614bf8714c214701a5f3. Both used the dev preset. The notes below each full desktop identify the build and controls. Every RGB pixel of the desktop was compared with the original capture. Only the separate caption area was added.

The source was a synthetic 960 × 540 chart with an animated progress line. The clips were saved locally. No recording was uploaded.

## Workbench

- [Dark before](before-dark.png) and [dark after](after-dark.png) show the tool row, label inspector and six overlapping bars. The selected label is visible for part of the clip across a 600 ms cut.
- [Light before](before-light.png) and [light after](after-light.png) show the same interaction with Silver UI enabled.
- [Annotate menu](tools.png) shows all eight tools and Text checked for the next label.
- [Minimum window](minimum.png) shows the light workbench with 150% text. The timing buttons use icons at this width.

## Live input and playback

With seed 2537, real mouse and keyboard events placed each tool along with Redact and Blur. A switch to Pen during a rectangle drag cancelled the rectangle. Four small slips near a line grip kept both endpoints still. A deliberate drag then moved only the second endpoint. Repeated Text and Step placements kept their tool armed. Enter committed the first label, Escape committed the second and returned to Select. Two rapid undo and redo cycles preserved Step numbers 1 and 2.

The run also started playback with Arrow armed, issued seven random seeks through the CLI, cut out part of the recording, dragged the selected label's end past 4.1 s and cancelled three near-edge drags. The CLI inspected the resulting state and drove the same review session.

## Independent export check

[Decoded saved copies](exports.png) shows a separate verification window on the live desktop. GStreamer decoded MP4 and WebM and Pillow decoded GIF. A red label remained visible in all three. The largest RGB channel in a 74 × 20 patch inside the black cover was 0, 0 and 3 out of 255 respectively.

The export test separately put a translucent red highlighter directly over a redaction, trimmed the clip, removed a middle interval and scaled the output. It checked decoded luminance and chroma before, during and after the mark in all three formats and WebP. Separate 30 fps MP4 and 15 fps GIF tests verified that a one-frame highlighter appeared only on the first frame after a cut. A playback test checked that the stored 33 ms frame shows a one-frame mark at 33,333 µs and that a highlighter appears at 1.8 s and disappears at 2.2 s over a redaction while the source picture is held. The export, review and recording service suites passed 94 tests with no skips. These checks cover this change on Cinnamon X11. They do not establish release acceptance on other desktops.
