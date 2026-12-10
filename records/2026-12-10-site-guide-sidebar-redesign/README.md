# put.gd-site PR #47: user guide sidebar, before and after

Pictures for https://github.com/patrick-hudson/put.gd-site/pull/47 (feat(userguide): regroup and
restyle the sidebar), head 201e0e63f9fd8ac7f4c29bee6f4943b664e68820.

- **Before:** live https://app.put.gd/userguide/ on 2026-12-10 around 03:00Z (2026-12-09 9:00 PM CST).
- **After:** the PR head built with `tools/userguide.py` (Zensical 0.0.74) and served locally.
- **Capture:** headless Google Chrome via Playwright. Desktop 1440×900 at 1x; phone 390×844 at 2x
  with the menu opened through the `__drawer` toggle. Dark and light via `prefers-color-scheme`.
- **Pages:** `capture.html` (top of the list) and `destinations-imgur.html` (deep in Destinations).

| File | What it shows |
| --- | --- |
| `desktop-capture.png` | Desktop, Capture page: before/after, dark and light, with the change notes |
| `desktop-imgur.png` | Desktop, Imgur page: Zensical scrolls the active row into view |
| `phone-capture.png` | Phone menu, Capture page: before/after, dark and light |
| `phone-imgur.png` | Phone menu, Imgur page: before/after, dark and light |
| `phone-imgur-scrolled-dark.png` | After, phone menu scrolled down to the current page, dark |

**Result:** the site header, the page body and the right-hand "On this page" list differ by zero
pixels between before and after at 1440×900 in both schemes; only the left sidebar changes.
