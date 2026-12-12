# Image quality in History

Kubuntu 26.04.1 on k72, Plasma Wayland 6.6.6 and Qt 6.10.2.
Dev build from 5a019ba03c9981160b937ed2ef8bdfa6e9a56679.
The Qt fixture links the app's settings, image cache and History widgets.
It uses an isolated profile and in-process session. The screenshots are
widget grabs of the running window on the native desktop.

The fixture selected Low and High in Settings → Capture, waited for each
save and cached the same synthetic screenshot twice. It deleted each input
copy before opening History. Both entries used the cached preview in the
expanded viewer. No remote image was fetched or uploaded.

- high-settings.png shows the quality selector and its storage notice.
- low-expanded.png shows the previous 256 px preview. Look at the smaller text.
- high-expanded.png shows the same view with High selected for generation.

Low stored 256 × 156 pixels in 11,643 bytes. High stored 1280 × 782 in
147,236 bytes. Byte sizes vary with content. The input was a synthetic
1440 × 880 screenshot of the separate main capture button change (#2563).

The fixture binary SHA-256 was
`eed038c1dc445d6f3946690b802a87541aaa51344e90b7bd8c69c9b6a9a6a4f5`.
The first harness placed previews outside the test History root. Rebuilding
the fixture with the session's own cache directory fixed the missing view.
No product change was needed. The installed nightly was left in place.
