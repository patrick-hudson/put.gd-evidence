# Choose the main capture button in Silver

Kubuntu 26.04.1 on k72, native Plasma Wayland 6.6.6, Qt 6.10.2.
Built the production MainWindow and SettingsWindow with the dev preset from
171d87eb37f2f21eb492653305229cb25dcd8535 plus the feature changes in
43dfc487cd3bf1e301fb171d61704a2ef40b2e19. Only test code changed after these
renders. The fixture binary SHA-256 was
`50892e0d293a5d5058a6770fd2afc5e58ca38523123964f64ef25e2213468deb`.
The installed 26.1208.8361 nightly package was left in place.

The Qt fixture used synthetic settings, an in-process session and a private
configuration directory. It changed the combo box on the Capture page and
waited for the saved preference before checking the header. Each image is
a widget grab from the running Wayland window. There were six successful
selections with one visible primary button each. No capture or upload was sent.

- [Region](region.png) shows the original default.
- [Region & edit](edit.png) shows the selected action at the top and the matching
  combo box below. The separate Edit button disappears when it becomes primary.
- [Window](window.png) and [History](history.png) show the same selection across
  pages. The destination is shown on the second line.
- [Monitor](monitor.png), [desktop](desktop.png) and [scrolling](scroll.png)
  show the remaining choices at 1440 × 880.
- [Narrow window](narrow.png) shows the longest label at 1060 × 680.

The compositor declined a programmatic popup grab without an input serial.
These renders establish the header and settings layout only. They do not
establish physical pointer input, menu grabbing, or end-to-end capture.
