# put.gd on NixOS 26.11, 19 December 2026

These are physical Wayland sessions on nixos66, x86_64. Each row started put.gd at login after a reboot. No test set the app's display, audio or library paths. The flake sessions had neither nix-ld nor appimage-run.

| Desktop | Install | Scroll height | H.264 + AAC | Distinct motion samples at 3 fps | Browser |
| --- | --- | ---: | ---: | ---: | --- |
| Hyprland | [Flake](hf2-link.png) | 3,961 px | 6.57 s | 17 | Firefox |
| Plasma 6 | [Flake](pf-link.png) | 5,294 px | 6.13 s | 18 | Firefox |
| Hyprland | [AppImage with nix-ld](hld-link.png) | 3,961 px | 6.10 s | 16 | Firefox |
| Plasma 6 | [AppImage with nix-ld](pld-link.png) | 5,521 px | 6.20 s | 19 | Firefox |
| Hyprland | [AppImage with appimage-run](hrun-link.png) | 3,961 px | 7.13 s | 18 | Firefox |
| Plasma 6 | [AppImage with appimage-run](prun-link.png) | 5,294 px | 6.73 s | 20 | Firefox |

All six showed a tray menu and produced PNGs from region, window and desktop shortcuts. All six reached the bottom of the test page. The Plasma flake and Plasma appimage-run reported “done”. The other four reported “end_of_content”. The editor applied a redaction. An isolated HTTP receiver checked the uploaded PNG byte for byte. Opening the History link made Firefox request the page and its image. The MP4 checks decoded samples from a moving counter. The original desktop pixels are preserved above each caption.

## Builds and updates

The [About window](pf-about.png) identifies the flake source as 0e4b4afa6640a04fadab7b5cbc513d5d0aa1c278. The [Updates panel](hf2-settings.png) directs updates through Nix. The build took 6 min 26 s on four cores with the SDK and Proton dependencies built. The controller, lab and AppImage launcher changes after this build did not change the flake application code.

The published AppImage was 26.1218.8782-nightly, commit 898d96cbdfc57d5e58d26c8f9b2daae7ab5bf253, SHA-256 72663add1fba6e0328378c3b5392bbfd35d9839642a9b27fb00411b79a77fc77. Separate zsync probes on both compatibility layers updated 26.1217.8757-nightly to that same digest.

## Proton Drive

The flake built the pinned helper in the Nix sandbox. All 104 helper tests passed. SHA-256 51b50c9c8f4a6edc6952ba697ba44a449024a7ff3b09d0386d6b2b67b0acf09c matched SOURCES.json.

Fresh references returned authentication_required on both native desktops and on Hyprland with each AppImage module separately. In each of those four cases the builder's own session passed its account and folder check, then uploaded a synthetic gradient privately. Each completed operation had one matching History entry and no share link. The user timer survived nixos-rebuild switch, passed its check and remained active after reboot. A final account and folder check passed on generation 22.

[Desktop measurements](measurements.json) and [private upload results](uploads.json) identify each run. No nightly was dispatched. The first signed substitution from a published tag and the scheduled desktop report depend on publication after merge.
