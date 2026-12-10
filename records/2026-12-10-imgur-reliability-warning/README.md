# Imgur destination reliability warning (put.gd-desktop #2499)

The Imgur panel in Destinations now opens with a warning box: "Imgur may stop working without notice".
These pictures come from `putgd-ui-catalog` renders (offscreen, synthetic catalog data), built on
aurora-amd from branch `feat/imgur-reliability-warning` at 464195c. The before pictures are the CI
`ui-catalog` artifact of nightly a35d7b7 (dark) and a render of the same nightly sources on aurora (light).

- `imgur-warning-dark.png`, `imgur-warning-light.png`: annotated before and after, side by side.
- `after-<scheme>-full-not-linked.png`, `after-<scheme>-full-linked.png`: the whole panel after the
  change, with Other uploads at Don't upload and linked to a second destination.
- `imgur-warning-aurora.png`: the real desktop. Aurora-amd, Plasma 6.8 on Wayland, under the desktop
  lock from 01:40Z to 01:41Z on 2026-12-10. It ran the CI AppImage `putgd-26.1210.8535-dev+g464195c268e7`
  from manual CI run 48447412251 on `candidate/imgur-warning-2499`, which is the PR head. The resident
  used private XDG folders, an Imgur destination was added through `ui.imgurDestination add`, and the
  picture was taken with `spectacle -f` and cropped to the window.

Result: the warning sits under the destination's title and description, above what Imgur takes and the
Account card. It's tinted with the theme's warningSurface token and has the amber alert glyph. The old
"How uploads reach Imgur" paragraph is gone, and its card is now "Check and test". gui_settings_destinations
and gui_theme_contrast passed on the same build.
