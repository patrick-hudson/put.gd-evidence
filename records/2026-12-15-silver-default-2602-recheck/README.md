# Silver as the default layout

[Desktop PR #2603](https://github.com/patrick-hudson/put.gd-desktop/pull/2603) changes the layout used when no choice was saved. The standard layout remains available in Settings → Advanced.

## Builds and method

The baseline ran from the extracted Ubuntu 24.04 DEB for 26.1215.8676-nightly (5f3e7e12b11ead8c07e935feaeb06d2f5dbc48a7, package SHA-256 6d3e6f56b2962cab093feb31d76c036bdb0d0fa48e2788e4dbd833ee3c60366d). The candidate used the dev preset with debug symbols disabled, Qt from each distribution and the verified AWS SDK 1.11.949. The source was dc09a563a74272dc28eed1b08cccc0aadcb9a3da, tree 594c1c48b58dee72dd558f10517a3a712d0db159. Source checksums matched on both hosts.

| Physical desktop | Executable | SHA-256 |
|---|---|---|
| Mint 22.3 Cinnamon 6.6.9 X11 (m74) | putgd | 4d57ab53653a829c45d23ed23442d8e994091911dd808dc2e4856797e26e6523 |
| Mint 22.3 Cinnamon 6.6.9 X11 (m74) | putgd-ui | ec41e68ac93c4157f7e1433fde79f671dc7ae525519cc84c01a668fc6b42ea28 |
| Mint 22.3 Cinnamon 6.6.9 X11 (m74) | putgd-cli | 51438f6d6188ce68a8af418454ac28d497703c06e32af1387df488ddb71747a5 |
| Mint 22.3 Cinnamon 6.6.9 X11 (m74) | putgd-capture | bb0f12bc2fb6149f57d9d99525b3d20c51e58a1a0e715512b4e0c249b463d7b4 |
| Kubuntu 26.04.1 Plasma 6.6.6 Wayland (k72) | putgd | 73ffed7e21a8536d927fb3e1f3897da71b972d14f9b594997c8e34877373cbd1 |
| Kubuntu 26.04.1 Plasma 6.6.6 Wayland (k72) | putgd-ui | 4efdc29dc61b27e4f17b9b041c87eb5a07742db13de81a628fc50f952dc55638 |
| Kubuntu 26.04.1 Plasma 6.6.6 Wayland (k72) | putgd-cli | c66cc6d65090448692caa67e74388276558ead616a46b01ea80991eb3ece5143 |
| Kubuntu 26.04.1 Plasma 6.6.6 Wayland (k72) | putgd-region | ddebc71d340ee2aa9af36d5c0e2f89ffe5cae091618d80fa310c80fdea0185fa |

Each test used private XDG directories and a new resident for each launch. We checked the saved key with settings.get, inspected the Advanced checkbox and the Silver-only main capture control through ui.settingsPage, and verified the rendered layouts on the physical desktop. We used settings.patch with the observed revision for changes between launches. The running window kept its layout after each save. Session sockets were 70 UTF-8 bytes. No uploads or user configuration were involved.

## Results

| Launch | Saved key | Override | Active layout | Checkbox |
|---|---|---|---|---|
| First launch | absent | unset | Silver | on |
| After saving an unrelated preference | absent | unset | Silver | on |
| Force Silver | false | 1 | Silver | off |
| Restart after removing override | false | unset | Standard | off |
| Force standard | true | 0 | Standard | on |
| Restart after removing override | true | unset | Silver | on |

On Cinnamon, real pointer clicks on the switch saved false, true and false in one window. The last change took effect on restart. The baseline started in standard with the switch off. Pictures show the full 1920 × 1080 desktop on a plain test backdrop, with the desktop panel covered by the build footer and an outline added to the setting.

- [Before](before-advanced.png)
- [After](first-advanced.png)
- [After switching off, before restarting](optout.png)

On both desktops we started a delayed desktop capture and a region selection in each saved layout. We checked the running helper's PUTGD_SILVER value (0 for standard, 1 for Silver) and cancelled each operation before capture. Mint used putgd-capture and Plasma used putgd-region. Plasma initially rejected capture because its installed desktop entry points to the packaged executable. The rerun used a copy in the private XDG data directory pointing to the development executable. No installed files changed.

On both builders, the Settings contract and GUI tests passed in both layouts, including reversing the switch during a pending save. The official MCP stdio round trip, Wayland region control and capture process integration tests passed on both. The surface fixture and History tests passed on Kubuntu.

The initial implementation missed the S3 shared-header contract and omitted an explicit true on the second save. The corrected build passed the header contract and the Settings round trip in both layouts. The catalog needed its own Silver header after that dependency was removed. These checks cover the layout change only. They do not establish release acceptance.
